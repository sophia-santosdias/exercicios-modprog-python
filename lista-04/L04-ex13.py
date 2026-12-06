# Lista 04 - Ex13: Cálculo de erros

import math

def erroAbsoluto(vExato, vAproximado):
    return abs(vExato - vAproximado)

def erroRelativo(vExato, vAproximado):
    return erroAbsoluto(vExato, vAproximado) / vAproximado

def erroPercentual(vExato, vAproximado):
    return erroRelativo(vExato, vAproximado) * 100

exato = math.pi
aproximado = 3.1415

print("Erro absoluto: ", erroAbsoluto(exato, aproximado))
print("Erro relativo: ", erroRelativo(exato, aproximado))
print("Erro percentual: ", erroPercentual(exato, aproximado), "%")
