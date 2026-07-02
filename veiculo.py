
from abc import ABC, abstractmethod

class Veiculo(ABC):

    def __init__(self, placa, modelo, cliente):
        self.placa = placa
        self.modelo = modelo
        self.cliente = cliente

    @abstractmethod
    def calcular_tarifa(self, horas):
        """Calcula o valor do estacionamento."""
        pass

    @abstractmethod
    def descricao(self):
        """Exibe a descrição do veículo."""
        pass

class Carro(Veiculo):

    def calcular_tarifa(self, horas):
        return horas * 8

    def descricao(self):
        return (
            f"Carro | Modelo: {self.modelo} | "
            f"Placa: {self.placa} | "
            f"Cliente: {self.cliente.nome}"
        )

class Moto(Veiculo):

    def calcular_tarifa(self, horas):
        return horas * 5

    def descricao(self):
        return (
            f"Moto | Modelo: {self.modelo} | "
            f"Placa: {self.placa} | "
            f"Cliente: {self.cliente.nome}"
        )

class Caminhao(Veiculo):

    def calcular_tarifa(self, horas):
        return horas * 15

    def descricao(self):
        return (
            f"Caminhão | Modelo: {self.modelo} | "
            f"Placa: {self.placa} | "
            f"Cliente: {self.cliente.nome}"
        )