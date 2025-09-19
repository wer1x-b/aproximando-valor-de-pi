# Aproximando o valor de π (Pi) usando o método de Monte Carlo

Este projeto utiliza o método de Monte Carlo para aproximar o valor de π (pi) por meio de simulação computacional.

## Como funciona

O algoritmo gera pontos aleatórios dentro de um quadrado de lado 1 e verifica quantos deles caem dentro de um quarto de círculo inscrito nesse quadrado. A razão entre os pontos dentro do círculo e o total de pontos é usada para estimar o valor de π.

O projeto também inclui uma visualização gráfica do processo.

## Requisitos

- Python 3.x
- matplotlib

Para instalar as dependências, execute o seguinte comando:
```sh
pip install matplotlib