# Lista 06 - Ex11:Escreva um programa que leia do teclado três inteiros representando dia, mês e ano de nascimento de um aluno e exiba a senha do aluno, string gerada a partir da concatenação da soma dos dígitos do dia com a soma dos dígitos do mês com a soma dos dois últimos dígitos do ano.

dia = input("Digite o dia de nascimento (dd): ")
mes = input("Digite o mês de nascimento (mm): ")
ano = input("Digite o ano de nascimento (aaaa): ")

soma_dia = int(dia[0]) + int(dia[1])
soma_mes = int(mes[0]) + int(mes[1])
soma_ano = int(ano[2]) + int(ano[3])

senha = str(soma_dia) + str(soma_mes) + str(soma_ano)
print(f"Senha gerada: {senha}")