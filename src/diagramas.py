"""
Módulo responsável por plotar os diagramas de Esforço Cortante e Momento Fletor
utilizando a biblioteca Matplotlib
"""

import matplotlib.pyplot as plt

def plotar_diagramas(eixo_x, cortante, momento, comprimento_viga, mostrar=True):
    """
    Recebe os vetores de coordenadas e esforços e retorna os gráficos.
    """
    #Cria uma figura com 2 subgráficos empilhados (1 coluna, 2 linhas)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    #GRÁFICO 1: Esforço Cortante (V)
    ax1.plot(eixo_x, cortante, color='tab:blue', linewidth=2.5, label='Cortante (V)')
    ax1.axhline(0, color='black', linewidth=0.8, linestyle='--') # Linha de base em zero
    ax1.fill_between(eixo_x, cortante, color='tab:blue', alpha=0.15) # Preenchimento leve
    ax1.set_ylabel('Cortante V (kN)')
    ax1.set_title(f'Diagrama de Esforços Internos - Viga de {comprimento_viga}m')
    ax1.grid(True, linestyle=':', alpha=0.6)
    ax1.legend(loc='upper right')

    #GRÁFICO 2: Momento Fletor (M)
    ax2.plot(eixo_x, momento, color='tab:red', linewidth=2.5, label='Momento Fletor (M)')
    ax2.axhline(0, color='black', linewidth=0.8, linestyle='--')
    ax2.fill_between(eixo_x, momento, color='tab:red', alpha=0.15)

    #Inverte o eixo Y para seguir a convenção
    ax2.invert_yaxis()

    ax2.set_ylabel('Momento M (kNm)')
    ax2.set_xlabel('Posição ao longo da viga (m)')
    ax2.grid(True, linestyle=':', alpha=0.6)
    ax2.legend(loc='upper right')

    #Ajusta o espaçamento entre os gráficos e exibe na tela
    plt.tight_layout()
    if mostrar:
        plt.show()
    return fig