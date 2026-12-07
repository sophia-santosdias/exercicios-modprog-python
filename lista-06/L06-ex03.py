# Lista 06 - Ex03: Escreva um programa que leia do teclado duas strings com no mínimo 15 caracteres cada e exiba a concatenação da primeira, sem os cinco primeiros caracteres, com a segunda, sem os últimos onze caracteres.

string1 = input('Digite a primeira string (mínimo 15 caracteres): ')
string2 = input('Digite a segunda string (mínimo 15 caracteres): ')

string1 = string1[5:]
string2 = string2[:-11]
resultado = string1 + string2
print(f'Resultado: {resultado}')
