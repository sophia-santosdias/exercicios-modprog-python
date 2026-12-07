# Lista 06 - Ex01: Escreva um programa que leia do teclado o nome de uma pessoa e exiba a quantidade de caracteres do nome.

nome = input('Digite o nome da pessoa: ')
quantidade_caracteres = len(nome)
print(f'O nome "{nome}" possui {quantidade_caracteres} caracteres.')
