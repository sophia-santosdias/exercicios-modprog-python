# Lista 06 - Ex05: Escreva um programa que leia do teclado uma string (s), um caractere (c) e um número inteiro (i), e exiba uma string igual a s, exceto que o elemento da posição i deve ser substituído pelo caractere c lido. 

s = input('Digite uma string: ')
c = input('Digite um caractere: ')
i = int(input('Digite um número inteiro: '))

string = ''
for i, l in enumerate(s):
    if i == i:
        string += c
    else:
        string += l

print(string)
