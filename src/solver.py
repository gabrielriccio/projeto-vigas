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
    mapa_incognitas = []

    'Montagem da matriz A (cada reação adiciona uma coluna na matriz A)'

    for apoio in viga.apoios:
        apoio.ry = 0.0
        apoio.rx = 0.0
        apoio.mz = 0.0
        if apoio.tipo == 'movel':
            #Adiciona uma coluna para a reação Vy
            A.append([0, 1, apoio.posicao]) #Reação vertical
            mapa_incognitas.append((apoio, 'ry'))
        elif apoio.tipo == 'fixo':
            #Adiciona colunas para as reações Vy e Hx
            A.append([1,0,0]) #Reação horizontal
            mapa_incognitas.append((apoio, 'rx'))
            A.append([0, 1, apoio.posicao]) #Reação vertical
            mapa_incognitas.append((apoio, 'ry'))
        elif apoio.tipo == 'engaste':
            #Adiciona colunas para as reações Vy, Hx e M
            A.append([1,0,0]) #Reação horizontal
            mapa_incognitas.append((apoio, 'rx'))
            A.append([0, 1, apoio.posicao]) #Reação vertical
            mapa_incognitas.append((apoio, 'ry'))
            A.append([0, 0, 1]) #Momento
            mapa_incognitas.append((apoio, 'mz'))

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
    try:
        X = np.linalg.solve(A, B)
        for (apoio, atributo), valor in zip(mapa_incognitas, X):
            setattr(apoio, atributo, float(valor))
        return dict(zip(mapa_incognitas, X))
    except np.linalg.LinAlgError:
        raise ValueError("Estrutura geometricamente instável (hipostática): embora existam 3 reações, os apoios não impedem todos os movimentos no plano (ex: falta restrição horizontal ou apoios na mesma posição).")

def calcular_esforcos_internos (viga, num_pontos = 1000):
    '''
    Calcula os esforços internos da Viga (Cortante V, Momento M) e retorna os 
    arrays V, M e as coordenadas.
    '''

    pontos = list(np.linspace(0, viga.comprimento, num_pontos))

    criticos = [] #Lista com pontos de criticos de mudança de carregamento
    
    for apoio in viga.apoios:
        criticos.append(apoio.posicao)
        
    for carga in viga.cargas_pontuais:
        criticos.append(carga.posicao)
            
    for m in viga.momentos_concentrados:
        criticos.append(m.posicao)
        
    for carga_dist in viga.cargas_distribuidas:
        criticos.append(carga_dist.x_inicio)
        criticos.append(carga_dist.x_fim)

    for xc in criticos:
        if xc - 1e-6 >= 0:
            pontos.append(xc - 1e-6)
        pontos.append(xc)
        if xc + 1e-6 <= viga.comprimento:
            pontos.append(xc + 1e-6)


    #Cria "régua" com n pontos de corte.
    eixo_x = np.unique(pontos)

    #Cria arrays preenchidos com zeros e de tamanho = num_pontos
    cortante = np.zeros(len(eixo_x))
    momento = np.zeros(len(eixo_x))

    #Laços de repetição para calcular os esforços internos
    for i, x in enumerate(eixo_x):

        V = 0
        M = 0 

        #Contribuição dos apoios (reações)
        for apoio in viga.apoios:

            if x >= apoio.posicao:
                V += apoio.ry
                M += apoio.ry * (x - apoio.posicao)
            
            if x >= apoio.posicao:
                M -= apoio.mz

        #Contribuição das cargas pontuais
        for carga in viga.cargas_pontuais:
            if x >= carga.posicao:
                V += carga.fy
                M += carga.fy * (x - carga.posicao)

        #Contribuição dos momentos concentrados
        for m in viga.momentos_concentrados:
            if x >= m.posicao:
                M -= m.valor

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