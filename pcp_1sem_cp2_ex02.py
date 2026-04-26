lado_aux = 0
mensagem = ''
lado_a = int(input("Informe um número para seu triângulo: "))
lado_b = int(input("Informe o segundo número para seu triângulo: "))
lado_c = int(input("Informe o terceiro número para seu triângulo: "))

if lado_a < lado_b:
  lado_aux = lado_a
  lado_a = lado_b
  lado_b = lado_aux

if lado_a < lado_c:
  lado_aux = lado_a
  lado_a = lado_c
  lado_c = lado_aux

if lado_b < lado_c:
  lado_aux = lado_b
  lado_b = lado_c
  lado_c = lado_aux

if lado_a >= lado_b + lado_c:
  mensagem = 'não formando um triângulo'
else:
  if lado_a**2 == lado_b**2 + lado_c**2:
    mensagem = 'formando um Triângulo Retângulo'
  elif lado_a**2 > lado_b**2 + lado_c**2:
    mensagem = 'formando um Triângulo Obtusângulo'
  else:
    mensagem = 'formando um Triângulo Acutângulo'

  if lado_a == lado_b == lado_c:
    mensagem += ' e Equilátero'
  elif lado_a == lado_b or lado_b == lado_c or lado_a == lado_c:
    mensagem += ' e Isósceles'

print(f'\nOs dados informados foram reordenados para lado A = {lado_a}, lado B = {lado_b} e lado C = {lado_c}, {mensagem}.')
