# Calcula Média de apenas 1 aluno
# n1 = float(input("Nota 1: "))
# n2 = float(input("Nota 2: "))
# media = (n1 + n2) / 2
# print(media)

# Estrutura de Repetição (For)
# for i in range(5):
#     print("Olá Mundo!")

# qtd = 10
# for i in range(qtd):
#     print(i, end=" ") # imprime na mesma linha
    
    
# for u in range(3):
#     print(f"\nRodada {u+1}")
#     num1 = int(input("Entre com um número: "))
#     num2 = int(input("Entre com um número: "))
#     soma = num1 + num2
#     print(f"O total é {soma}")


# Variável Acumuladora
# soma = 0
# for i in range(5):
#     numero = float(input("Digite um número: "))
#     soma += numero

# print(f"O total é {soma}")

soma = 0
for v in range(5):
    venda = float(input("Informa o valor: "))
    
    if venda > 100:
        soma += venda
        print(f"Valor de {venda} somado")
    else:
        print("Valor não computado")
        
print(f"\nTotal de R$ {soma}")