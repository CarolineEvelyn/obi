N = int(input("Digite o número de participantes: "))
K = int(input("Digite o número mínimo de candidatos: "))

notas = [int(input(f"Digite a nota do participante {i + 1}: ")) for i in range(N)]
notas.sort()

print(f"A {K}ª maior nota (mínimo para passar) é: {notas[N - K]}")

