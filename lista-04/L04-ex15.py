# Lista 04 - Ex15: Desenvolver funções auxiliares a partir de uma função dada.

def maior(n1, n2):
    if n1 > n2: 
        return n1 
    return n2

def media(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def par(n):
    if n % 2 == 0: 
        return 1 
    return 0

#Funções Prontas
def main(): 
    n1 = int(input('Entre com o 1o número: ')) 
    n2 = int(input('Entre com o 2o número: ')) 
    n3 = int(input('Entre com o 3o número: ')) 
    aux = maior(n1, n2) 
    print('O maior número lido é %d' % maior(aux, n3)) 
    print('O valor médio lido é %d' % media(n1, n2, n3)) 
    # A partir daqui não é mais para os fracos 
    nPares = par(n1) + par(n2) + par(n3) 
    print('A quantidade de números pares lida é %d' % nPares) 
    return 
# Bloco principal 
main()