# Lista 05 - Ex03: Escreva um programa que leia do teclado as duas notas de um aluno, calcule e exiba a média aritmética das notas (calculada por uma função). Exiba também a situação do aluno: aprovado, se média aritmética maior ou igual a 5.0 e nenhuma das duas notas inferior a 3.0 ou reprovado em caso contrário. 

def calcula_media(n1, n2):
    return (n1 + n2) / 2

nota1 = float(input('Digite com a nota 1: '))
nota2 = float(input('Digite com a nota 2: '))

media = calcula_media(nota1, nota2)

if media >= 5 and nota1 >= 3 and nota2 >= 3:
    print('Aprovado!')
else:
    print('Reprovado!')
    