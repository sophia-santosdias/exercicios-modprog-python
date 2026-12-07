# Lista 06 - Ex07: Escreva um programa que leia do teclado o nome de uma pessoa e exiba a string formada pela segunda letra, pela letra do meio e pela penúltima letra. 

nome = input('Digite o nome de uma pessoa: ')
segunda = nome[1]
meio = nome[len(nome)//2]
penultima = nome[-2]

print(f'{segunda}{meio}{penultima}')
