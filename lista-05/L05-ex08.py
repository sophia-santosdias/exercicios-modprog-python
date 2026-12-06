# Lista 05 - Ex08: Faça um programa que leia o valor de uma prestação (vp), o tempo (em dias) de atraso do pagamento (t) dessa prestação e a taxa de juros diária (i) cobrada pela instituição financiadora. Calcule e mostre o montante a ser pago (m), utilizando a equação a seguir: m = vp + (vp * i / 100 * t) + vf * te. Sabe-se que para prestações com mais de 10 dias de atraso é cobrado um valor fixo (vf) por dia excedente (te=t-10, se t > 10). Este valor deve ser obtido, via teclado, somente quando for necessário. 

vp = float(input('Digite o valor da prestação: '))
t = int(input('Digite o tempo de atraso (em dias): '))
i = float(input('Digite a taxa de juros diária (em %): '))

te = vf = 0
if t > 10:
    te = t - 10
    vf = float(input('Digite o valor fixo por dia excedente: '))

m = vp + (vp * i / 100 * t) + vf * te
print('Montante a ser pago: R$ {:.2f}'.format(m))
