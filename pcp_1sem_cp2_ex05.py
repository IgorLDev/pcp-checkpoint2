def pode_aprovar(idade, renda, valor):
    if idade > 18 and valor <= renda * 20:
        return True
    return False

def definir_taxa(parcelas):
    if parcelas <= 6:
        return 0.05
    elif parcelas <= 12:
        return 0.08
    else:
        return 0.10

def calcular_parcela(valor, taxa, parcelas):
    i = taxa
    n = parcelas
    pmt = valor * ((i * (1 + i) ** n) / ((1 + i) ** n - 1))
    return pmt

def calcular_total(parcela, parcelas):
    return parcela * parcelas

def calcular_juros(total, valor):
    return total - valor

nome = input("Informe o nome do cliente: ")
idade = int(input("Informe a Idade: "))
renda = float(input("Informe a Renda mensal: "))
valor = float(input("Informe o valor desejado do empréstimo: "))
parcelas = int(input("Informe o número de parcelas (3 a 24): "))

while parcelas < 3 or parcelas > 24:
    print("Número de parcelas inválido!")
    parcelas = int(input("Número de parcelas (3 a 24): "))

if pode_aprovar(idade, renda, valor):

    taxa = definir_taxa(parcelas)
    parcela = calcular_parcela(valor, taxa, parcelas)
    total = calcular_total(parcela, parcelas)
    juros = calcular_juros(total, valor)

    print("\n---- Empréstimo APROVADO ----")
    print(f"- Cliente: {nome}")
    print(f"- Valor financiado: R${valor:.2f}")
    print(f"- Taxa de juros: {taxa*100:.0f}% ao mês")
    print(f"- Valor da parcela: R${parcela:.2f}")
    print(f"- Total pago: R${total:.2f}")
    print(f"- Total de juros: R${juros:.2f}")
    print("------------------------------")

else:
    print("\nEmpréstimo NEGADO.")