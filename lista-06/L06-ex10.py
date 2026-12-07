# Lista 06 - Ex10:  Escreva um programa que leia do teclado uma string representando uma data de nascimento (no formato 'dd/mm/aaaa') e exiba uma senha gerada da seguinte forma: dígitos do dia + '$' + dígitos do mês invertidos + '#' + dígitos do mês + '!' + dígitos do dia invertidos + '@' + dígitos do ano 

dtNasc = input("Digite a data de nascimento (dd/mm/aaaa): ")
dia = dtNasc[0:2]
mes = dtNasc[3:5]
ano = dtNasc[6:10]

senha = dia + '$' + mes[::-1] + '#' + mes + '!' + dia[::-1] + '@' + ano
print(f"Senha gerada: {senha}")
