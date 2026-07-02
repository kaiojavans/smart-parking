# Smart Parking System

## Descrição

O Smart Parking System é um sistema backend desenvolvido em Python com foco em Programação Orientada a Objetos (POO).

O objetivo do projeto é simular o funcionamento de um estacionamento, permitindo o controle de clientes, veículos, vagas, entradas, saídas, cálculo de valores e geração de relatórios.

O sistema foi desenvolvido como atividade acadêmica para aplicação prática dos conceitos estudados na disciplina de Programação Orientada a Objetos.

## Objetivo

Simular um sistema de estacionamento real, com controle completo de:

- Cadastro de clientes
- Cadastro de veículos
- Gerenciamento de vagas
- Registro de entrada e saída de veículos
- Cálculo de tarifas
- Geração de relatórios
- Tratamento de erros

## Funcionalidades

### 1. Cadastro de Cliente
Permite cadastrar clientes no sistema com nome e CPF.

### 2. Cadastro de Veículo
Permite cadastrar veículos e associá-los a um cliente.

### 3. Entrada de Veículo
Registra a entrada de um veículo no estacionamento e gera um ticket.

### 4. Saída de Veículo
Registra a saída do veículo, calcula o valor da permanência e libera a vaga.

### 5. Relatório
Exibe um resumo geral do sistema com informações sobre clientes, veículos e vagas.

### 6. Tratamento de Erros
O sistema trata erros como:
- Veículo não encontrado
- Estacionamento lotado
- Entrada inválida de dados

## Conceitos de Programação Orientada a Objetos utilizados

### Classes e Objetos
Estrutura base do sistema, representando entidades como Cliente, Veículo, Vaga e Ticket.

### Herança
Classes como Carro, Moto e Caminhão herdam da classe Veículo.

### Polimorfismo
Métodos como calcular_tarifa e descricao possuem comportamentos diferentes em cada classe.

### Abstração
Uso de classes abstratas para definir estruturas base obrigatórias.

### Encapsulamento lógico
Separação entre regras de negócio e interação com o usuário.

### Tratamento de exceções
Uso de exceções personalizadas para controle de erros.

## Estrutura do Projeto

smart_parking/
│
├── main.py # Menu principal e execução do sistema
├── estacionamento.py # Lógica central do estacionamento
├── pessoa.py # Classes Cliente e Funcionario
├── veiculo.py # Classes Veículo (Carro, Moto, Caminhão)
├── vaga.py # Controle de vagas
├── ticket.py # Geração de tickets
├── pagamento.py # Simulação de pagamentos
└── excecoes.py # Exceções personalizadas

## Tecnologias utilizadas

- Python 3
- Programação Orientada a Objetos (POO)
- Estruturas de controle (if, while, for)
- Tratamento de exceções (try/except)
- Entrada de dados via terminal
- Modularização de código

## Fluxo do sistema

1. Cadastro de cliente
2. Cadastro de veículo
3. Registro de entrada
4. Registro de saída
5. Geração de ticket
6. Relatório final

## Aprendizados

Este projeto permitiu a aplicação prática dos principais conceitos de Programação Orientada a Objetos, incluindo:

- Organização de código em múltiplos arquivos
- Uso de classes e objetos
- Herança e polimorfismo
- Abstração
- Tratamento de exceções
- Desenvolvimento de lógica de sistema

## Conclusão

O Smart Parking System demonstra a construção de um sistema organizado, modular e baseado em Programação Orientada a Objetos, simulando um cenário real de estacionamento com controle completo de operações.

