"""
Módulo que define as classes para representar os elementos de uma viga, 
incluindo apoios, cargas e momentos.
"""

class Apoio:
    def __init__(self, tipo: str, posicao: float):
        """
        tipo: 'movel' (1 reação vertical)
              'fixo' (2 reações: vertical e horizontal)
              'engaste' (3 reações: vertical, horizontal e momento)
        posicao: coordenada x do apoio na viga
        """
        self.tipo = tipo
        self.posicao = posicao
        self.rx = 0.0
        self.ry = 0.0
        self.mz = 0.0

class CargaPontual:
    def __init__(self, fx: float, fy: float, posicao: float):
        """
        fx: valor da força horizontal (positivo para a direita)
        fy: valor da força vertical (positivo para cima)
        posicao: coordenada x da carga na viga
        """
        self.fx = fx
        self.fy = fy
        self.posicao = posicao

class CargaDistribuida:
    def __init__(self, qy: float, x_inicio: float, x_fim: float):
        """
        qy: valor da carga distribuída na direção vertical (positivo para cima)
        x_inicio: coordenada x do início da carga distribuída
        x_fim: coordenada x do fim da carga distribuída
        """
        self.qy = qy
        self.x_inicio = x_inicio
        self.x_fim = x_fim

        #Cálculo da resultante da carga distribuída
        self.comprimento = self.x_fim - self.x_inicio
        self.resultante = self.qy * self.comprimento
        self.posicao_resultante = (self.x_inicio + self.x_fim) / 2 

class MomentoConcentrado:
    def __init__(self, valor: float, posicao: float):
        """
        valor: valor do momento concentrado (positivo para sentido anti-horário)
        posicao: coordenada x do momento na viga
        """
        self.valor = valor
        self.posicao = posicao

class Viga:
    def __init__(self, comprimento: float):
    # Inicializa a viga e cria listas para armazenar seus elementos
        self.comprimento = comprimento
        self.apoios = []
        self.cargas_pontuais = []
        self.cargas_distribuidas = []
        self.momentos_concentrados = []

    def adicionar_apoio(self, apoio: Apoio):
        self.apoios.append(apoio)

    def adicionar_carga_pontual(self, carga: CargaPontual):
        self.cargas_pontuais.append(carga)

    def adicionar_carga_distribuida(self, carga: CargaDistribuida):
        self.cargas_distribuidas.append(carga)

    def adicionar_momentos(self, momento: MomentoConcentrado): 
        self.momentos_concentrados.append(momento)
    