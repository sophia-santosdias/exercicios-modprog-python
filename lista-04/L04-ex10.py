# Lista 04 - Ex10: Escreva uma função que receba duas horas (hora e minuto) e retorne a diferença entre elas em horas e minutos. A função deve utilizar as funções do exercício anterior (retornaMinutos e exibeHora).

def retornaMinutos(hora, min):
    return hora * 60 + min

def exibeHora(minutos):
    hora = minutos // 60
    min = minutos % 60
    return f'{hora:02d}:{min:02d}'

hora1 = 14
min1 = 35
hora2 = 12
min2 = 10

diferenca = retornaMinutos(hora1, min1) - retornaMinutos(hora2, min2)
print(f'Diferença entre {hora1:02d}:{min1:02d} e {hora2:02d}:{min2:02d} é {exibeHora(diferenca)}')
