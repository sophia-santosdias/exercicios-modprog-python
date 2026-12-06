# Lista 05 - Ex07: Escreva um programa que leia o valor de uma compra e o número de parcelas que serão usadas para saldar essa compra. O programa deve exibir o valor da entrada e o valor das parcelas. A loja só parcela 70% do valor da compra e cobra 20% de taxa de administração de crédito sobre o total do valor parcelado, quando o número de parcelas for maior do que 10. O valor da taxa de administração deve ser adicionado ao valor a ser parcelado. Escreva uma função para calcular o valor das parcelas. 

valor = float(input('Digite o valor da compra: '))
parcelas = int(input('Digite o número de parcelas: '))

def calcular_parcelas(valor, parcelas):
    valor_entrada = valor * 0.3
    valor_parcelado = valor * 0.7
    if parcelas > 10:
        taxa_administracao = valor_parcelado * 0.2
        valor_parcelado += taxa_administracao
    valor_parcela = valor_parcelado / parcelas
    print('Valor da entrada: R$ {:.2f}'.format(valor_entrada))
    print('Valor das parcelas: R$ {:.2f}'.format(valor_parcela))

calcular_parcelas(valor, parcelas)
