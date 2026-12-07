# Lista 06 - Ex09: Escreva um programa que leia do teclado o numerador e o denominador de uma fração, ambos inteiros, e exiba uma string no seguinte formato: numerador/denominador = resultado da divisão.

numerador = int(input("Digite o numerador: "))
denominador = int(input("Digite o denominador: "))

print(f"{numerador}/{denominador} = {numerador / denominador}")
