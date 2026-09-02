"""
Módulo importa as classes, monta a viga de testes e chama o solver 
para calcular as reações de apoio.
"""

from modelo import Apoio, CargaPontual, CargaDistribuida, MomentoConcentrado, Viga
from solver import calcular_reacoes, calcular_esforcos_internos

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

        print("\nReações de Apoio encontradas:")
        for nome, valor in reacoes.items():
            print(f"\n {nome}: {valor:.2f} kN")

        # 2. CHAMA A SUA NOVA FUNÇÃO DE ESFORÇOS INTERNOS
        # Pedimos 11 pontos para ver os valores de metro em metro (0, 1, 2, 3, 4, 5...)
        x_coords, cortante, fletor = calcular_esforcos_internos(minha_viga, reacoes, num_pontos=11)

        print("\n--- DIAGRAMA NUMÉRICO (Cortante e Fletor) ---")
        print(f"{'Posição (m)':<12} | {'Cortante V (kN)':<16} | {'Fletor M (kNm)':<16}")
        print("-" * 50)
        
        for x, v, m in zip(x_coords, cortante, fletor):
            print(f"{x:<12.2f} | {v:<16.2f} | {m:<16.2f}")

    except ValueError as erro:
        print(f"\nERRO DE CÁLCULO: {erro}")

if __name__ == "__main__":
    main()