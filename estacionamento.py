
#Controle todo o funcionamento do estacionamento.

from ticket import Ticket
from excecoes import (
    EstacionamentoLotadoError,
    VeiculoNaoEncontradoError
)

class Estacionamento:

    def __init__(self):
        self.clientes = []
        self.veiculos = []
        self.vagas = []
        self.tickets = []

#Cadastro
    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def cadastrar_veiculo(self, veiculo):
        self.veiculos.append(veiculo)
        veiculo.cliente.adicionar_veiculo(veiculo)

    def adicionar_vaga(self, vaga):
        self.vagas.append(vaga)

#Busca
    def buscar_veiculo(self, placa):
        for veiculo in self.veiculos:
            if veiculo.placa == placa:
                return veiculo

        raise VeiculoNaoEncontradoError(placa)

    def buscar_ticket(self, placa):
        for ticket in self.tickets:
            if ticket.veiculo.placa == placa:
                return ticket

        raise VeiculoNaoEncontradoError(placa)

#Entrada
    def registrar_entrada(self, placa):
        veiculo = self.buscar_veiculo(placa)

        for vaga in self.vagas:
            if not vaga.ocupada:
                vaga.ocupar()

                ticket = Ticket(veiculo, vaga)
                self.tickets.append(ticket)

                print(f"\nVeículo {placa} entrou no estacionamento.")
                print(f"Vaga {vaga.numero} ocupada.")

                return

        raise EstacionamentoLotadoError()

 
#Saida
    def registrar_saida(self, placa, horas):
        ticket = self.buscar_ticket(placa)

        ticket.finalizar_ticket(horas)
        ticket.exibir_ticket()

        ticket.vaga.liberar()

        self.tickets.remove(ticket)


#Listagem
    def listar_vagas(self):

        print("\n===== VAGAS =====")

        for vaga in self.vagas:

            status = "Ocupada" if vaga.ocupada else "Livre"

            print(
                f"Vaga {vaga.numero} | "
                f"{vaga.tipo} | "
                f"{status}"
            )

    def listar_clientes(self):

        print("\n===== CLIENTES =====")

        for cliente in self.clientes:
            cliente.exibir_dados()
            print()

    def listar_veiculos(self):

        print("\n===== VEÍCULOS =====")

        for veiculo in self.veiculos:
            print(veiculo.descricao())

#Relatório
    def relatorio(self):

        vagas_livres = 0

        for vaga in self.vagas:
            if not vaga.ocupada:
                vagas_livres += 1

        print("\n========== RELATÓRIO ==========")
        print(f"Clientes cadastrados : {len(self.clientes)}")
        print(f"Veículos cadastrados : {len(self.veiculos)}")
        print(f"Vagas livres         : {vagas_livres}")
        print(f"Veículos estacionados: {len(self.tickets)}")
        print("===============================")