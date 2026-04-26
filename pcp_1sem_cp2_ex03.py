mensagem = '\nNota inserida inválida! Digite entre 0 e 10.'
cp1 = float(input("Insira a nota do Checkpoint 1: "))
while cp1 < 0 or cp1 > 10:
    print(mensagem)
    cp1 = float(input("Nota do Checkpoint 1: "))

cp2 = float(input("Insira a nota do Checkpoint 2: "))
while cp2 < 0 or cp2 > 10:
    print(mensagem)
    cp2 = float(input("Nota do Checkpoint 2: "))

cp3 = float(input("Insira a nota do Checkpoint 3: "))
while cp3 < 0 or cp3 > 10:
    print(mensagem)
    cp3 = float(input("Nota do Checkpoint 3: "))

sp1 = float(input("Insira a nota da Sprint 1: "))
while sp1 < 0 or sp1 > 10:
    print(mensagem)
    sp1 = float(input("Nota da Sprint 1: "))

sp2 = float(input("Insira a nota da Sprint 2: "))
while sp2 < 0 or sp2 > 10:
    print(mensagem)
    sp2 = float(input("Nota da Sprint 2: "))

gs = float(input("Insira a nota da Global Solution: "))
while gs < 0 or gs > 10:
    print(mensagem)
    gs = float(input("Nota da Global Solution: "))

menor = cp1

if cp2 < menor:
    menor = cp2

if cp3 < menor:
    menor = cp3

media = (((cp1 + cp2 + cp3 - menor) + sp1 + sp2) / 4) * 0.4 + gs * 0.6

mediaPeso = media * 0.4

print(f"\nMédia do semestre: {media:.1f}")
print(f"Média do semestre com peso: {mediaPeso:.1f}")