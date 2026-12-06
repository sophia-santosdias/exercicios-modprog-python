# Lista 04 - Ex09: Escreva uma função que receba o dia, mês e ano de nascimento de uma pessoa e retorne uma senha gerada a partir da soma dos dígitos do dia, mês e ano. A senha deve ser formada pela concatenação das somas dos dígitos do dia, mês e ano.

def somaDigitos(num):
    dezena = num //10
    unidade = num % 10
    return dezena + unidade

def geraSenha(dia, mes, ano):
    str1 = str(somaDigitos(dia))
    str2 = str(somaDigitos(mes))
    str3 = str(somaDigitos(ano))
    return str1 + str2 + str3

