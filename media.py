notas = []

for i in range(2):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)

media = sum(notas) / len(notas)

print(f"Média final: {media:.2f}")
