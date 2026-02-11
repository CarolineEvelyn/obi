N = int(input("Quantas pessoas foram infectadas inicialmente?: "))
R = int(input("Qual o fator reprodutivo (R)?: "))
P = int(input("Alvo de pessoas infectadas (P): "))

total = N
novos = N
dia = 0

while total < P:
    novos *= R
    total += novos
    dia += 1
    print(f"Dia {dia}: {total} infectados (novos no dia: {novos})")

print(f"\nNúmero de dias até atingir {P} infectados: {dia}")
  