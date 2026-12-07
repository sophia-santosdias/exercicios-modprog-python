# Lista 06 - Ex04: Escreva um programa que leia do teclado o nome e a idade de uma pessoa e que exiba a frase: 'fulano, meu nome é Python e eu tenho x anos', onde fulano e x são, respectivamente, o nome e o dobro da idade lida pelo programa

nome = input('Digite o nome: ')
idade = int(input('Digite a idade: '))
print(f'{nome}, meu nome é Python e eu tenho {idade * 2} anos')
