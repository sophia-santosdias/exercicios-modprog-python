# Lista 04 - Ex14: Calculando perímetro de um triângulo.

def calculaDistancia(x1, y1, x2, y2):
    return ((x2 - x1)**2 + (y2 - y1)**2)**(1/2)

xA = float(input("Digite a coordenada x do ponto A: "))
yA = float(input("Digite a coordenada y do ponto A: "))
xB = float(input("Digite a coordenada x do ponto B: "))
yB = float(input("Digite a coordenada y do ponto B: "))
xC = float(input("Digite a coordenada x do ponto C: "))
yC = float(input("Digite a coordenada y do ponto C: "))

distAB = calculaDistancia(xA, yA, xB, yB)
distAC = calculaDistancia(xA, yA, xC, yC)
distBC = calculaDistancia(xB, yB, xC, yC)

perimetro = distAB + distAC + distBC

print(f'Distância entre A e B: {distAB:.2f}')