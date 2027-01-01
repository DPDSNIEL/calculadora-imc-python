# Calculadora de IMC em Python

Exercício de Python que calcula o Índice de Massa Corporal (IMC) no terminal, mostra a classificação e a faixa de peso ideal.

## Como usar

Requer apenas Python 3.

```bash
python aula_01.py
```

O programa pede nome, idade, altura em metros e peso em quilos. Use ponto no lugar da vírgula, como `1.75`. A idade é solicitada, mas ainda não entra no cálculo.

## Cálculo

`IMC = peso / altura²`

| IMC | Classificação no programa |
| --- | --- |
| Menor que 18,5 | Abaixo do peso |
| 18,5 a menos de 25 | Peso normal |
| 25 a menos de 30 | Sobrepeso |
| 30 a menos de 35 | Obesidade grau I |
| 35 a menos de 40 | Obesidade grau II |
| 40 ou mais | Obesidade grau III |

A faixa de peso ideal usa os limites de IMC 18,5 e 25.

Este é um exercício de programação e não substitui uma avaliação profissional.
