# Lista 04 - Ex07: Cálculo do Preço Básico e Aplicação de Desconto Utilizando o Código do Produto (XXYY)

def calculaBaseEDesconto(codigo):
    precoBase = (codigo // 100) * 15.00 + (codigo % 100)
    desconto = (codigo % 100) / 100
    print(f'Preço base: R$ {precoBase:.2f}')
    print(f'Desconto: {desconto:.2%}')
    print(f'Preço final: R$ {precoBase * (1 - desconto):.2f}')

