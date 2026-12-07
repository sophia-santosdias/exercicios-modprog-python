# Lista 06 - Ex02: Escreva um programa que leia do teclado uma string e o tamanho de uma linha de texto e exiba a string centralizada na linha. Não se preocupe se o tamanho da string resultante for uma unidade menor do que o tamanho da linha.

string = input('Digite uma string: ')
tamanho = int(input('Digite o tamanho da linha: '))
print(f'{string:^{tamanho}}')
