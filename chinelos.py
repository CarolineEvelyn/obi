N = int(input("Número de tamanhos de chinelos no estoque: "))
P = int(input("Número de pedidos de chinelos: "))
estoque = []

# Inicializa o estoque com os tamanhos fornecidos
for i in range(N):
    x = int(input(f"Quantidade de chinelos do tamanho {i+1}: "))
    estoque.append(x)

total = 0

# Processa os pedidos
for k in range(P):
    p = int(input("Tamanho do chinelo pedido: "))
    if 1 <= p <= N and estoque[p-1] > 0:  # Verifica se o tamanho é válido e há estoque
        estoque[p-1] -= 1
        total += 1

# Imprime o resultado
print(total)