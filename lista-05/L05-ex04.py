# Lista 05 - Ex04: Escreva um programa que leia do teclado as duas notas de um aluno e o seu número de faltas. Calcule e exiba a média aritmética das notas (calculada por uma função). O aluno está aprovado, se média aritmética maior ou igual a 5.0 e número de faltas < 15. Exiba mensagem de parabéns apenas se aluno aprovado. Se aprovado e média superior a 9.0 convide-o para monitor no próximo semestre. 

def calcula_media(n1, n2):
    return (n1 + n2) / 2

nota1 = float(input('Digite com a nota 1: '))
nota2 = float(input('Digite com a nota 2: '))

media = calcula_media(nota1, nota2)
faltas = int(input('Digite com o número de faltas: '))

if media >= 5 and faltas < 15:
    print('Aprovado!')
    if media > 9:
        print('Seja monitor(a) da turma!')
    