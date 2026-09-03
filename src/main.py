"""
Módulo importa as classes, monta a viga de testes e chama o solver 
para calcular as reações de apoio.
"""

from modelo import Apoio, CargaPontual, CargaDistribuida, MomentoConcentrado, Viga
from solver import calcular_reacoes, calcular_esforcos_internos
from diagramas import plotar_diagramas

def main():
    print("Iniciando o cálculo das reações de apoio...")

    #Criar da viga de teste
    minha_viga = Viga(comprimento = 5.0) 

    #Criar e Adicionar apoios
    apoio_a = Apoio(tipo='movel', posicao=0.0)
    apoio_b = Apoio(tipo='fixo', posicao=5.0)

    minha_viga.adicionar_apoio(apoio_a)
    minha_viga.adicionar_apoio(apoio_b)

    #Criar e adicionar as cargas
    carga_centro = CargaPontual(fx=0.0,fy=-10,posicao=2.5)
    minha_viga.adicionar_carga_pontual(carga_centro)

    #Adicionar o Solver
    try:
        reacoes = calcular_reacoes(minha_viga)
        eixo_x, cortante, momento = calcular_esforcos_internos(minha_viga, reacoes, num_pontos = 200)

        #Imprime as reações de apoio
        print("\nReações de Apoio encontradas:")
        for nome, valor in reacoes.items():
            print(f"\n {nome}: {valor:.2f} kN")

        #Chama o módulo diagramas e plota o gráfico
        print("\nGerando gráficos de Cortante e Fletor...")
        plotar_diagramas(eixo_x, cortante, momento, minha_viga.comprimento)

    except ValueError as erro:
        print(f"\nERRO DE CÁLCULO: {erro}")

if __name__ == "__main__":
    main()