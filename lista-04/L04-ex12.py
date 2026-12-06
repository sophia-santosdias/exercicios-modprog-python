# Lista 04 - Ex12: Escreva uma função que receba as dimensões de um paralelepípedo e o raio e altura de um cilindro, e retorne o volume do paralelepípedo menos o volume do cilindro.
from math import pi

def retornaVolume(a, b, h):
    return a * b * h

def volumeCilindro(r, h):
    return pi * (r ** 2) * h

def volume(a, b, h, r):
    return retornaVolume(a, b, h) - volumeCilindro(r, h)

print(volume(5, 5, 5, 2))

