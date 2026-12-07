# Lista 06 - Ex08: Escreva um programa que leia do teclado duas strings e exiba a concatenação da primeira com o inverso da segunda, com exceção do primeiro caractere de cada uma.

s1 = input('Digite a primeira string: ')
s2 = input('Digite a segunda string: ')

concatenacao = s1[1:] + s2[::-1][:-1]
print(concatenacao)
