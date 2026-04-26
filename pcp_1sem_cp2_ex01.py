peso_carga_kg = 0
preco_carga_kg = 0
preco_carga = 0
valor_imposto_por = 0
valor_total = 0

cod_origem = int(input("Informe o número do Estado de Origem (1 a 5): "))
peso_carga = float(input("Informe o peso da carga do caminhão (toneladas): "))
cod_carga = int(input("Informe o código da carga (10 a 40): "))

match cod_origem:
  case 1:
    valor_imposto_por = 0.35
  case 2:
    valor_imposto_por = 0.25
  case 3:
    valor_imposto_por = 0.15
  case 4:
    valor_imposto_por = 0.05
  case 5:
    valor_imposto_por = 0

if cod_carga >= 10 and cod_carga <= 20:
  preco_carga_kg = 100
elif cod_carga >= 21 and cod_carga <= 30:
  preco_carga_kg = 250
elif cod_carga >= 31 and cod_carga <= 40:
  preco_carga_kg = 340

peso_carga_kg = peso_carga * 1000
preco_carga = peso_carga_kg * preco_carga_kg
valor_imposto = preco_carga * valor_imposto_por
valor_total = preco_carga + valor_imposto


print("\n---- Dados informados ----")
print(f"- Código de Origem: {cod_origem}")
print(f"- Peso da carga: {peso_carga}(t)")
print(f"- Código da carga: {cod_carga}")
print("--------------------------")

print("\n---- Dados resultantes ----")
print(f"- Peso Carga KG: {peso_carga_kg}KG")
print(f"- Preço Carga: R${preco_carga:.2f}")
print(f"- Valor Imposto: R${valor_imposto:.2f}")
print(f"- Valor Total R${valor_total:.2f}")
print("---------------------------")
