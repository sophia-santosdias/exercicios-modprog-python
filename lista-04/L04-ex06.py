# Lista 04 - Ex06: Escreva uma função que receba as quatro notas de um aluno (Física, Inglês, Matemática e Português) e, utilizando a função do exercício anterior (calculaPercent), retorne o seu grau final, calculado da seguinte forma: 

def calculaPercent(valor, percentual):
    resultado = valor * (percentual/100)
    return resultado

def calculaGrau(fis, ing, mat, port):
    grau = calculaPercent(fis, 40) + calculaPercent(ing, 20) + calculaPercent(mat, 15) + calculaPercent(port, 25)
    return grau

