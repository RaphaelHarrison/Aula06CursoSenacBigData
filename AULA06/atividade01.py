# um algoritmo que receba 4 notas de cada aluno e calcule a média
# as notas devem ser informadas pelo usuário
# o programa deve realizar esse cálculo para 10 alunos e ao final de cada exibir a média correspondente

for s in range(10):
    print(f"Aluno {s+1}")
    nota1 = float(input("Entre com a primeira nota: "))
    nota2 = float(input("Entre com a segunda nota: "))
    nota3 = float(input("Entre com a terceira nota: "))
    nota4 = float(input("Entre com a quarta nota: "))
    media = (nota1+nota2+nota3+nota4) / 4
    print(f"Média do aluno: {media}\n")