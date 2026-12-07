# Lista 06 - Ex06: Escreva um programa que leia do teclado uma string e exiba uma outra string com o caractere '#' no início, no meio e no final dela.

s = input('Digite uma string: ')
meio = int(len(s) // 2)

string = '#' + s[:meio] + '#' + s[meio:] + '#'
print(string)
