# ============================================================
# EXERCÍCIO 1
# Fazer um Algoritmo para calcular a soma das faltas do 1º Bimestre de um aluno.
# ============================================================

print("=" * 50)
print("EXERCÍCIO 1 - Soma das Faltas do 1º Bimestre")
print("=" * 50)

# Solicita as faltas de cada mês do bimestre (2 meses = 1 bimestre)
falta_mes1 = int(input("Digite as faltas do 1º mês: "))
falta_mes2 = int(input("Digite as faltas do 2º mês: "))

soma_faltas = falta_mes1 + falta_mes2

print(f"\nTotal de faltas no 1º Bimestre: {soma_faltas}")
print()


# ============================================================
# EXERCÍCIO 2
# Fazer um Algoritmo para calcular a soma de três notas de um aluno.
# ============================================================

print("=" * 50)
print("EXERCÍCIO 2 - Soma de Três Notas")
print("=" * 50)

nota1 = float(input("Digite a 1ª nota: "))
nota2 = float(input("Digite a 2ª nota: "))
nota3 = float(input("Digite a 3ª nota: "))

soma_notas = nota1 + nota2 + nota3

print(f"\nSoma das notas: {soma_notas}")
print()


# ============================================================
# EXERCÍCIO 3
# Fazer um Algoritmo para calcular a média de três notas de um aluno.
# ============================================================

print("=" * 50)
print("EXERCÍCIO 3 - Média de Três Notas")
print("=" * 50)

nota1 = float(input("Digite a 1ª nota: "))
nota2 = float(input("Digite a 2ª nota: "))
nota3 = float(input("Digite a 3ª nota: "))

media = (nota1 + nota2 + nota3) / 3

print(f"\nMédia das notas: {media:.2f}")
print()


# ============================================================
# EXERCÍCIO 4
# Converter horas e minutos para apenas minutos.
# ============================================================

print("=" * 50)
print("EXERCÍCIO 4 - Converter Horas e Minutos para Minutos")
print("=" * 50)

horas = int(input("Digite as horas: "))
minutos = int(input("Digite os minutos: "))

total_minutos = (horas * 60) + minutos

print(f"\nTotal em minutos: {total_minutos}")
print()


# ============================================================
# EXERCÍCIO 5
# Converter temperatura de Celsius para Fahrenheit.
# Fórmula: °F = 32 + 1.8 × °C
# ============================================================

print("=" * 50)
print("EXERCÍCIO 5 - Celsius para Fahrenheit")
print("=" * 50)

celsius = float(input("Digite a temperatura em Celsius: "))

fahrenheit = 32 + (1.8 * celsius)

print(f"\nTemperatura em Fahrenheit: {fahrenheit:.2f}°F")
print()


# ============================================================
# EXERCÍCIO 6
# Calcular a hipotenusa de um triângulo retângulo.
# ============================================================

print("=" * 50)
print("EXERCÍCIO 6 - Cálculo da Hipotenusa")
print("=" * 50)

import math

cateto1 = float(input("Digite o valor do 1º cateto: "))
cateto2 = float(input("Digite o valor do 2º cateto: "))

hipotenusa = math.sqrt(cateto1**2 + cateto2**2)

print(f"\nHipotenusa: {hipotenusa:.2f}")
print()


# ============================================================
# EXERCÍCIO 7
# Calcular MÉDIA A = (A*3 + B*4 + C*2 + D*5) / 14
# ============================================================

print("=" * 50)
print("EXERCÍCIO 7 - Média Ponderada (Pesos 3,4,2,5)")
print("=" * 50)

A = int(input("Digite o valor de A: "))
B = int(input("Digite o valor de B: "))
C = int(input("Digite o valor de C: "))
D = int(input("Digite o valor de D: "))

MEDAA = (A * 3 + B * 4 + C * 2 + D * 5) / 14

print(f"\nMÉDIA A = {MEDAA:.2f}")
print()


# ============================================================
# EXERCÍCIO 8
# Calcular MÉDIA = (A*7 + B*3 + C*4 + D*2) / 16
# ============================================================

print("=" * 50)
print("EXERCÍCIO 8 - Média Ponderada (Pesos 7,3,4,2)")
print("=" * 50)

A = int(input("Digite o valor de A: "))
B = int(input("Digite o valor de B: "))
C = int(input("Digite o valor de C: "))
D = int(input("Digite o valor de D: "))

MEDIA = (A * 7 + B * 3 + C * 4 + D * 2) / 16

print(f"\nMÉDIA = {MEDIA:.2f}")
print()


# ============================================================
# EXERCÍCIO 9
# Calcular nova prestação com atraso.
# Fórmula: Nova Prestação = Prestação Atual + (Prestação Atual * Taxa * Dias) / 100
# ============================================================

print("=" * 50)
print("EXERCÍCIO 9 - Cálculo de Prestação com Atraso")
print("=" * 50)

prestacao_atual = float(input("Digite o valor da prestação atual: R$ "))
taxa_juros = float(input("Digite a taxa de juros (% ao dia): "))
dias_atraso = int(input("Digite os dias de atraso: "))

nova_prestacao = prestacao_atual + (prestacao_atual * taxa_juros * dias_atraso) / 100

print(f"\nNova prestação: R$ {nova_prestacao:.2f}")
print(f"Juros pagos: R$ {nova_prestacao - prestacao_atual:.2f}")
print()


# ============================================================
# EXERCÍCIO 10
# Calcular Volume de um Cilindro Regular.
# Fórmula: Volume = Área da Base × Altura, onde Área da Base = π × R²
# ============================================================

print("=" * 50)
print("EXERCÍCIO 10 - Volume do Cilindro")
print("=" * 50)

PI = 3.14

raio = float(input("Digite o raio do cilindro: "))
altura = float(input("Digite a altura do cilindro: "))

area_base = PI * (raio ** 2)
volume_cilindro = area_base * altura

print(f"\nÁrea da base: {area_base:.2f}")
print(f"Volume do cilindro: {volume_cilindro:.2f}")
print()


# ============================================================
# EXERCÍCIO 11
# Calcular Volume de um Cone Regular.
# Fórmula: Volume = (Área da Base × Altura) / 3, onde Área da Base = π × R²
# ============================================================

print("=" * 50)
print("EXERCÍCIO 11 - Volume do Cone")
print("=" * 50)

PI = 3.14

raio = float(input("Digite o raio do cone: "))
altura = float(input("Digite a altura do cone: "))

area_base = PI * (raio ** 2)
volume_cone = (area_base * altura) / 3

print(f"\nÁrea da base: {area_base:.2f}")
print(f"Volume do cone: {volume_cone:.2f}")
print()


# ============================================================
# EXERCÍCIO 12
# Calcular Área de um Cilindro Regular.
# Fórmula: Área = 2 × Área da Base + Área Lateral
#          Área da Base = π × R²
#          Área Lateral = 2 × π × R × Altura
# ============================================================

print("=" * 50)
print("EXERCÍCIO 12 - Área do Cilindro")
print("=" * 50)

PI = 3.14

raio = float(input("Digite o raio do cilindro: "))
altura = float(input("Digite a altura do cilindro: "))

area_base = PI * (raio ** 2)
area_lateral = 2 * PI * raio * altura
area_total = 2 * area_base + area_lateral

print(f"\nÁrea da base: {area_base:.2f}")
print(f"Área lateral: {area_lateral:.2f}")
print(f"Área total do cilindro: {area_total:.2f}")
print("=" * 50)