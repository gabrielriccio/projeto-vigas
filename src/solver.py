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