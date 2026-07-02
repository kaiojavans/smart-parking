
#Classe que mostra ticket de estacionamento. Ela registra a entrada, a saída e calcula o valor da permanência.

class Ticket:
    #Representa um ticket de estacionamento.

    def __init__(self, veiculo, vaga):
        self.veiculo = veiculo
        self.vaga = vaga
        self.horas = 0
        self.valor = 0

    def finalizar_ticket(self, horas):
        #Finaliza o ticket informando o tempo de permanência.

        self.horas = horas
        self.valor = self.veiculo.calcular_tarifa(horas)

    def exibir_ticket(self):
        #Exibe as informações do ticket.

        print("\n========== TICKET ==========")
        print(f"Cliente : {self.veiculo.cliente.nome}")
        print(f"Veículo : {self.veiculo.modelo}")
        print(f"Placa   : {self.veiculo.placa}")
        print(f"Vaga    : {self.vaga.numero}")
        print(f"Horas   : {self.horas}")
        print(f"Valor   : R$ {self.valor:.2f}")
        print("============================")