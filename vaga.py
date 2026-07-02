

from excecoes import VagaOcupadaError, VagaLivreError

class Vaga:
    
    #Representa uma vaga do estacionamento.
    def __init__(self, numero, tipo):
        self.numero = numero
        self.tipo = tipo
        self.ocupada = False

    def ocupar(self):

        #Ocupa a vaga.Lança exceção se ela já estiver ocupada.
        if self.ocupada:
            raise VagaOcupadaError(self.numero)

        self.ocupada = True

    def liberar(self):

        #Libera a vaga.Lança exceção se ela já estiver livre.
        if not self.ocupada:
            raise VagaLivreError(self.numero)

        self.ocupada = False

    def esta_livre(self):
        #Retorna True se a vaga estiver livre.
        return not self.ocupada

    def exibir_dados(self):
        #Retorna informações da vaga.

        status = "Ocupada" if self.ocupada else "Livre"

        print(f"Vaga: {self.numero}")
        print(f"Tipo: {self.tipo}")
        print(f"Status: {status}")