# Lista 05 - Ex05: Escreva um programa que leia o saldo atual de uma conta bancária e o valor sacado pelo cliente titular da conta. O programa deve exibir o novo saldo da conta (após o saque) e, em caso de saldo negativo, uma mensagem de alerta para o client. Caso o saldo devedor seja maior do que 10.000,00, o programa deve enviar uma mensagem solicitando que o cliente compareça à sua agência. 

saldo = float(input('Digite o saldo da conta: '))
saque = float(input('Digite o valor do saque: '))
novoSaldo = saldo - saque

print(f'Novo saldo da conta: {novoSaldo:.2f}')
if novoSaldo < 0:
    print('Saldo negativo!')
    if novoSaldo < -10000:
        print('Compareça imediatamente ao banco!')
