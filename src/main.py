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
    minha_viga = Viga(comprimento = 4.0) 

    #Criar e Adicionar apoios
    apoio_a = Apoio(tipo='fixo', posicao = 0.0)
    apoio_b = Apoio(tipo='movel', posicao = 4.0)
    
    

    minha_viga.adicionar_apoio(apoio_a)
    minha_viga.adicionar_apoio(apoio_b)
    

    #Criar e adicionar as cargas
    carga = MomentoConcentrado(20, 2)
    minha_viga.adicionar_momentos(carga)

    #Adicionar o Solver
    try:
        reacoes = calcular_reacoes(minha_viga)
        eixo_x, cortante, momento = calcular_esforcos_internos(minha_viga, num_pontos = 200)

        #Imprime as reações de apoio
        print("\nReações de Apoio encontradas:")
        for apoio in minha_viga.apoios:
            print(f"Apoio ({apoio.tipo} em {apoio.posicao}m):")
            if apoio.tipo in ['fixo', 'engaste']:
                print(f"  Rx = {apoio.rx:.2f} kN")
            print(f"  Ry = {apoio.ry:.2f} kN")
            if apoio.tipo == 'engaste':
                print(f"  Mz = {apoio.mz:.2f} kNm")

        #Chama o módulo diagramas e plota o gráfico
        print("\nGerando gráficos de Cortante e Fletor...")
        plotar_diagramas(eixo_x, cortante, momento, minha_viga.comprimento)

    except ValueError as erro:
        print(f"\nERRO DE CÁLCULO: {erro}")

if __name__ == "__main__":
    main()