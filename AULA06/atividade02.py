#faça um algoritmo que receba valores de vendas e calcule um desconto de 10% para vendas acima de R$ 1000,00
#o programa deve exibir o valor de venda e, se houver, o valor do desconto aplicado
# o sistema deve repetir o processo e só terminar quando o usuário responder N

resposta = "S"
while resposta != "N":
    valor = float(input("ENtre com o valor da venda: "))
    if valor > 1000:
        novo_valor = valor - (valor * 0.10)
        print(f'O valor total da compra foi de {novo_valor}')
    else:
        print(f"O valor total da compra foi de {valor}")
    resposta = input("Quer continuar? [S/N] ").upper().strip()
    
    