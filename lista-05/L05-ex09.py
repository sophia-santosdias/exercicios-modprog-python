# Lista 05 - Ex09: Para cada kg de peixe vendido, paga-se R$1,15 de imposto. Além disso, quando o peso dos peixes excede a quota diária definida pelo regulamento de pesca, que é de 50 kg, paga-se uma multa de R$4,00 por quilo excedente. O valor da multa, entretanto, não pode ultrapassar R$1.000,00. Escreva um programa que leia o peso total dos peixes, calcule e exiba o valor do imposto que será pago. Caso ele ultrapassa quota diária, o programa deve exibir o valor da multa. 

pesoTotal = float(input('Digite o peso total dos peixes (em kg): '))
imposto = pesoTotal * 1.15
print(f'O valor do imposto a ser pago é: R$ {imposto:.2f}')

if pesoTotal > 50:
    excesso = pesoTotal - 50
    multa = excesso * 4.00
    if multa > 1000:
        multa = 1000
    print(f'O valor da multa a ser paga é: R$ {multa:.2f}')
