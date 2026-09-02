"""
Módulo de cálculos matemáticos (sistemas lineares e cálculo de reações)
"""

import numpy as np

def calcular_reacoes(viga):
    """
    Recebe um objeto da classe Viga e retorna as reações de apoio.
    O sistema linear é montado como A * X = B
    """
    A = [] #Matriz de coeficientes
    nomes_reacoes = [] #Nomes das incógnitas (reações)

    'Montagem da matriz A (cada reação adiciona uma coluna na matriz A)'

    for apoio in viga.apoios:
        if apoio.tipo == 'movel':
            #Adiciona uma coluna para a reação Vy
            A.append([0, 1, apoio.posicao]) #Reação vertical
            nomes_reacoes.append(f"Vy ({apoio.posicao}m)")
        elif apoio.tipo == 'fixo':
            #Adiciona colunas para as reações Vy e Hx
            A.append([1,0,0]) #Reação horizontal
            nomes_reacoes.append(f"Hx ({apoio.posicao}m)")
            A.append([0, 1, apoio.posicao]) #Reação vertical
            nomes_reacoes.append(f"Vy ({apoio.posicao}m)")
        elif apoio.tipo == 'engaste':
            #Adiciona colunas para as reações Vy, Hx e M
            A.append([1,0,0]) #Reação horizontal
            nomes_reacoes.append(f"Hx ({apoio.posicao}m)")
            A.append([0, 1, apoio.posicao]) #Reação vertical
            nomes_reacoes.append(f"Vy ({apoio.posicao}m)")
            A.append([0, 0, 1]) #Momento
            nomes_reacoes.append(f"M ({apoio.posicao}m)")

    #Verifica se a viga é isoestática (3 equações para 3 incógnitas)
    #Obs: essa é uma condição necessária, porém não suficiente
    if len(A) != 3:
        raise ValueError("A viga não é isoestática. Número de equações diferente de 3.")

    #Transpõe a matriz A para que cada coluna represente uma incógnita
    A = np.array(A).T

    'Montagem do vetor B (termos independentes)'
    soma_fx = 0
    soma_fy = 0
    soma_m = 0  #Momento em torno da origem (x=0)

    #Contribuição das cargas pontuais
    for carga in viga.cargas_pontuais:
        soma_fx += carga.fx
        soma_fy += carga.fy
        soma_m += carga.fy * carga.posicao

    #Contribuição das cargas distribuídas
    for carga in viga.cargas_distribuidas:
        soma_fy += carga.resultante
        soma_m += carga.resultante * carga.posicao_resultante

    #Contribuição dos momentos concentrados
    for momento in viga.momentos_concentrados:
        soma_m += momento.valor

    #VETOR B (Negativo porque as reações são opostas às cargas)
    B = np.array([-soma_fx, -soma_fy, -soma_m])

    #Resolução do sistema linear A * X = B
    X = np.linalg.solve(A, B)

    #Retorna um dicionário com os nomes das reações e seus valores
    return dict(zip(nomes_reacoes, X))

def calcular_esforcos_internos (viga, reacoes, num_pontos = 1000):
    '''
    Calcula os esforços internos da Viga (Cortante V, Momento M) e retorna os 
    arrays V, M e as coordenadas.
    '''

    #Cria "régua" com 1000 pontos de corte.
    eixo_x = np.linspace(0, viga.comprimento, num_pontos)

    #Cria arrays preenchidos com zeros e de tamanho = num_pontos
    cortante = np.zeros(num_pontos)
    momento = np.zeros(num_pontos)

    #Laços de repetição para calcular os esforços internos
    for i, x in enumerate(eixo_x):
        x = eixo_x[i]

        V = 0
        M = 0 

        #Contribuição dos apoios (reações)
        for apoio in viga.apoios:

            #Chaves de busca no dicionário de reações
            nome_vy =  f"Vy ({apoio.posicao}m)"
            nome_m = f"M ({apoio.posicao}m)"

            if nome_vy in reacoes:
                if x >= apoio.posicao:
                    V += reacoes[nome_vy]
                    M += reacoes[nome_vy] * (x - apoio.posicao)
            if nome_m in reacoes:
                if x >= apoio.posicao:
                    M += reacoes[nome_m]

        #Contribuição das cargas pontuais
        for carga in viga.cargas_pontuais:
            if x >= carga.posicao:
                V += carga.fy
                M += carga.fy * (x - carga.posicao)

        #Contribuição dos momentos concentrados
        for momento in viga.momentos_concentrados:
            if x >= momento.posicao:
                M += momento.valor

        #Contribuição das cargas distribuídas
        for carga in viga.cargas_distribuidas:
            if x >= carga.x_inicio and x <= carga.x_fim:
                V += carga.qy * (x - carga.x_inicio)
                M += (carga.qy * (x - carga.x_inicio)) * ((x - carga.x_inicio)/2)
            elif x >= carga.x_fim:
                V += carga.resultante
                M += carga.resultante * (x - carga.posicao_resultante)

        #Armazena os resultados acumulados dentro dos arrays
        cortante[i] = V
        momento[i] = M

    return eixo_x, cortante, momento