# Lista 05 - Ex06: Escreva um programa que leia a quantidade de pessoas convidadas para uma festa e exiba quantos garrafões de 5 litros de água deverão ser comprados, assumindo-se que cada pessoa irá consumir 500 ml.

pessoas = int(input('Digite o número de pessoas: '))

litros = 0.5 * pessoas
qtdGarrafas = litros / 5
print(f'Quantidade de garrafas de 5 litros necessárias: {qtdGarrafas:.2f}')
