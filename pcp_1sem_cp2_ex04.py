def calcular_horas_extras(salario_base, horas):
    return salario_base * 0.015 * horas

def calcular_descontos_faltas(salario_base, faltas):
    return salario_base * 0.02 * faltas

def calcular_bonus(cargo, recebeu_bonus):
    if recebeu_bonus.lower() == 's' or recebeu_bonus.lower() == 'sim':
        if cargo == 1:
            return 1000
        elif cargo == 2:
            return 500
        elif cargo == 3:
            return 300
        elif cargo == 4:
            return 100
    return 0

nome = input("Informe o nome do funcionário: ")
cargo = int(input("Informe o cargo (1-Gerente, 2-Analista, 3-Assistente, 4-Estagiário): "))
salario_base = float(input("Informe o salário base: "))
horas_extras = int(input("Informe o total de horas extras: "))
faltas = int(input("Informe o total de faltas no mês: "))
recebeu_bonus = input("O funcionário recebeu bônus por desempenho? (s/n): ")

valor_horas_extras = calcular_horas_extras(salario_base, horas_extras)
descontos = calcular_descontos_faltas(salario_base, faltas)
bonus = calcular_bonus(cargo, recebeu_bonus)

acrescimos = valor_horas_extras + bonus
salario_bruto = salario_base + acrescimos
salario_final = salario_bruto - descontos

print("\n----- Folha de Pagamento -----")
print(f"- Funcionário: {nome}")
print(f"- Salário bruto: R${salario_bruto:.2f}")
print(f"- Total de acréscimos: R${acrescimos:.2f}")
print(f"- Total de descontos: R${descontos:.2f}")
print(f"- Salário final: R${salario_final:.2f}")
print("-------------------------------")