# Lista 05 - Ex02: Escreva um programa que leia do teclado as duas notas de um aluno, calcule e exiba a média aritmética das notas (calculada por uma função). O programa deve, adicionalmente, exibir uma mensagem de parabéns caso o aluno esteja aprovado (média superior ou igual a 5.0). 

def calcula_media(n1, n2):
    return (n1 + n2) / 2

nota1 = float(input('Digite com a nota 1: '))
nota2 = float(input('Digite com a nota 2: '))

media = calcula_media(nota1, nota2)

if media >= 5:
    print(f'Parabéns! Aprovado!')
    