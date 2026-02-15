'''a, b, c = input().split()

a = int(a)
b = int(b)
c = int(c)

print(f"{max(a, b, c)} eh o maior")





x1, y1 = input().split()
x2, y2 = input().split()

x1 = float(x1)
y1 = float(y1)
x2 = float(x2)
y2 = float(y2)

distancia = ((x2 - x1)**2 + (y2 - y1)**2) **0.5

print(f"{distancia:.4f}")







n = int(input())

horas = n // 3600
resto = n % 3600

minutos = resto // 60
segundos = resto % 60

print(f"{horas}:{minutos}:{segundos}")



idade = int(input())

ano = idade // 365
resto = idade % 365

mes = resto // 30
dia = resto % 30

print(f"{ano} ano(s)")
print(f"{mes} mes(es)")
print(f"{dia} dia(s)")


valor = float(input())

centavos_totais = int(valor * 100)

notas = [10000, 5000, 2000, 1000, 500, 200]  # em centavos
moedas = [100, 50, 25, 10, 5, 1]  # em centavos

print("NOTAS:")
for nota in notas:
    quantidade = centavos_totais // nota
    centavos_totais %= nota
    print(f"{quantidade} nota(s) de R$ {nota/100:.2f}")

print("MOEDAS:")
for moeda in moedas:
    quantidade = centavos_totais // moeda
    centavos_totais %= moeda
    print(f"{quantidade} moeda(s) de R$ {moeda/100:.2f}")


A, B, C, D = input().split()

A = int(A)
B = int(B)
C = int(C)
D = int(D)

if B > C and D > A and C + D > A + B and C and D > 0 and A % 2 == 0:
    print("Valores aceitos")
else:
    print("Valores não aceitos")

import math

# Lê os valores A, B, C
A, B, C = map(float, input().split())

# Calcula o delta
delta = B**2 - 4*A*C

# Verifica se é possível calcular
if A == 0 or delta < 0:
    print("Impossivel calcular")
else:
    # Calcula as raízes
    R1 = (-B + math.sqrt(delta)) / (2*A)
    R2 = (-B - math.sqrt(delta)) / (2*A)
    
    # Imprime com 5 casas decimais
    print(f"R1 = {R1:.5f}")
    print(f"R2 = {R2:.5f}")


valor = float(input())

if valor >= 0 and valor <= 25:
    print("Intervalo [0,25]")
elif valor > 25 and valor <= 50:
    print("Intervalo (25,50]")
elif valor > 50 and valor <= 75:
    print("Intervalo (50,75]")
elif valor > 75 and valor <= 100:
    print("Intervalo (75,100]")
else:
    print("Fora de intervalo")




codigo, quantidade = map(int, input().split())

if codigo == 1:
    preço = 4
elif codigo == 2:
    preço = 4.50
elif codigo == 3:
    preço = 5
elif codigo == 4:
    preço = 2
elif codigo == 5:
    preço = 1.50

total = quantidade * preço

print(f"Total: R$ {total:.2f}")




n1, n2, n3, n4 = map(float, input().split())

# Calcula a média ponderada
media = (n1 * 2 + n2 * 3 + n3 * 4 + n4 * 1) / 10

# Imprime a média com 1 casa decimal
print(f"Media: {media:.1f}")

if media >= 7.0:
    print("Aluno aprovado.")
elif media < 5.0:
    print("Aluno reprovado.")
else:  # 5.0 <= media <= 6.9
    print("Aluno em exame.")
    exame = float(input())
    print(f"Nota do exame: {exame:.1f}")
    
    nova_nota = (exame + media) / 2
    
    if nova_nota >= 5.0:
        print("Aluno aprovado.")
    else:
        print("Aluno reprovado.")
    
    print(f"Media final: {nova_nota:.1f}")

x, y = map(float, input().split())

if x == 0 and y == 0:
    print("Origem")
elif x == 0:
    print("Eixo Y")
elif y == 0:
    print("Eixo X")
elif x > 0 and y > 0:
    print("Q1")
elif x < 0 and y > 0:
    print("Q2")
elif x < 0 and y < 0:
    print("Q3")
else:
    print("Q4")


# Lê os três valores inteiros
a, b, c = map(int, input().split())

# Guarda os valores originais em uma lista
valores_originais = [a, b, c]

# Cria uma nova lista ordenada
valores_ordenados = sorted(valores_originais)

# Imprime os valores em ordem crescente
for v in valores_ordenados:
    print(v)

# Linha em branco
print()

# Imprime os valores na ordem original
for v in valores_originais:
    print(v)




a, b = map(int, input().split())

if a % b == 0:
    print("Sao Multiplos")
elif b % a == 0:
    print("Sao Multiplos")
else:
    print("Nao sao Multiplos")


a, b, c = map(int. input().split())

# Lê três valores de ponto flutuante (A, B e C)
a, b, c = map(float, input().split())

# Ordena os valores em ordem decrescente
# Assim garantimos que A seja o maior dos três lados
valores = sorted([a, b, c], reverse=True)
A, B, C = valores

# Verifica se os três lados formam um triângulo
# A condição para NÃO formar um triângulo é:
# se o maior lado (A) for maior ou igual à soma dos outros dois (B + C)
if A >= B + C:
    print("NAO FORMA TRIANGULO")

else:
    # Se chegou aqui, forma um triângulo.
    # Agora verificamos o tipo de triângulo quanto aos ângulos:

    # Se A² == B² + C² → Triângulo Retângulo (ângulo de 90°)
    if A**2 == B**2 + C**2:
        print("TRIANGULO RETANGULO")

    # Se A² > B² + C² → Triângulo Obtusângulo (ângulo maior que 90°)
    elif A**2 > B**2 + C**2:
        print("TRIANGULO OBTUSANGULO")

    # Se A² < B² + C² → Triângulo Acutângulo (todos os ângulos menores que 90°)
    elif A**2 < B**2 + C**2:
        print("TRIANGULO ACUTANGULO")

    # Agora verificamos o tipo de triângulo quanto aos lados:

    # Se todos os lados são iguais → Triângulo Equilátero
    if A == B == C:
        print("TRIANGULO EQUILATERO")

    # Se apenas dois lados são iguais → Triângulo Isósceles
    elif A == B or A == C or B == C:
        print("TRIANGULO ISOSCELES")

        



hora_inicio, hora_fim = map(int, input().split())

if hora_inicio >= hora_fim:
    duracao = (24 - hora_inicio) + hora_fim
else:
    duracao = hora_fim - hora_inicio

print(f"O JOGO DUROU {duracao} HORA(S)")





# Lê os quatro valores inteiros
hora_inicio, minuto_inicio, hora_fim, minuto_fim = map(int, input().split())

# Converte tudo para minutos
inicio_total_minutos = hora_inicio * 60 + minuto_inicio
fim_total_minutos = hora_fim * 60 + minuto_fim

# Calcula a duração em minutos
if fim_total_minutos > inicio_total_minutos:
    duracao_minutos = fim_total_minutos - inicio_total_minutos
else:
    duracao_minutos = (24 * 60 - inicio_total_minutos) + fim_total_minutos

# Converte para horas e minutos
horas = duracao_minutos // 60
minutos = duracao_minutos % 60

print(f"O JOGO DUROU {horas} HORA(S) E {minutos} MINUTO(S)")


salario = float(input())

# Lê o salário do funcionário
salario = float(input())

# Define as faixas e percentuais de reajuste
if salario <= 400.00:
    percentual = 15
elif salario <= 800.00:
    percentual = 12
elif salario <= 1200.00:
    percentual = 10
elif salario <= 2000.00:
    percentual = 7
else:
    percentual = 4

# Calcula o reajuste e novo salário
reajuste = (salario * percentual) / 100
novo_salario = salario + reajuste

# Imprime os resultados
print(f"Novo salario: {novo_salario:.2f}")
print(f"Reajuste ganho: {reajuste:.2f}")
print(f"Em percentual: {percentual} %")




palavra1 = input()
palavra2 = input()
palavra3 = input()

if palavra1 == "vertebrado":
    if palavra2 == "ave":
        if palavra3 == "carnivoro":
            print("aguia")
        else: 
            print("pomba")

    else:
        if palavra3 == "onivoro":
            print("homem")
        else:
            print("vaca")

else:
    if palavra2 == "inseto":
        if palavra3 == "hematofago":
            print("pulga")
        else:
            print("lagarta")

    else:
        if palavra3 == "hematofago":
            print("sanguessuga")
        else:
            print("minhoca")



ddd = int(input())

if ddd == 61:
    print("Brasilia")
elif ddd == 71:
    print("Salvador")
elif ddd == 11:
    print("Sao Paulo")
elif ddd == 21:
    print("Rio de Janeiro")
elif ddd == 32:
    print("Juiz de Fora")
elif ddd == 19:
    print("Campinas")
elif ddd == 27:
    print("Vitoria")
elif ddd == 31:
    print("Belo Horizonte")
else:
    print("DDD nao cadastrado")



# Lê o valor do salário
salario = float(input())

# Se o salário for até 2000, não paga imposto
if salario <= 2000:
    print("Isento")

else:
    # Inicializa o imposto em 0
    imposto = 0

    # Se estiver entre 2000.01 e 3000.00 → 8% sobre o valor acima de 2000
    if salario <= 3000:
        imposto = (salario - 2000) * 0.08

    # Se estiver entre 3000.01 e 4500.00 → 8% sobre 1000 + 18% sobre o valor acima de 3000
    elif salario <= 4500:
        imposto = (1000 * 0.08) + ((salario - 3000) * 0.18)

    # Se for acima de 4500 → soma 8% dos primeiros 1000, 18% dos próximos 1500 e 28% do resto
    else:
        imposto = (1000 * 0.08) + (1500 * 0.18) + ((salario - 4500) * 0.28)

    # Mostra o valor formatado com duas casas decimais
    print(f"R$ {imposto:.2f}")



m = int(input())

if m == 1:
    print("January")
elif m == 2:
    print("February")
elif m == 3:
    print("March")
elif m == 4:
    print("April")
elif m == 5:
    print("May")
elif m == 6:
    print("June")
elif m == 7:
    print("July")
elif m == 8:
    print("August")
elif m == 9:
    print("September")
elif m == 10:
    print("October")
elif m == 11:
    print("November")
elif m == 12:
    print("December")



for c in range(2, 100, 2):
    print(c)


# -*- coding: utf-8 -*-

positivos = 0  # cria a variável antes do loop

for i in range(6):
    valor = float(input())
    if valor > 0:
        positivos = positivos + 1

print(f"{positivos} valores positivos")


# Lê o dia inicial (ex: "Dia 5") e pega só o número
dia_inicio = int(input().split()[1])

# Lê a hora inicial (ex: "08 : 12 : 23")
h_inicio, m_inicio, s_inicio = map(int, input().split(" : "))

# Lê o dia final (ex: "Dia 9")
dia_fim = int(input().split()[1])

# Lê a hora final (ex: "06 : 13 : 23")
h_fim, m_fim, s_fim = map(int, input().split(" : "))

# Converte tudo para segundos
inicio_seg = s_inicio + m_inicio * 60 + h_inicio * 3600 + dia_inicio * 86400
fim_seg = s_fim + m_fim * 60 + h_fim * 3600 + dia_fim * 86400

# Calcula a diferença total em segundos
duracao = fim_seg - inicio_seg

# Converte de volta para dias, horas, minutos e segundos
dias = duracao // 86400
duracao = duracao % 86400

horas = duracao // 3600
duracao = duracao % 3600

minutos = duracao // 60
segundos = duracao % 60

# Mostra o resultado no formato pedido
print(f"{dias} dia(s)")
print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundos} segundo(s)")



positivos = 0
soma = 0

for i in range (6):
    valor = int(input())
    if valor > 0:
        positivos += 1
        soma += valor

media = soma/positivos

print(f"{positivos} valores positivos")
print(f"{media:.1f}")


pares = 0 

for i in range(5):
    valor = int(input())
    if valor % 2 == 0:
        pares = pares + 1

print(f"{pares} valores pares")


pares = 0
impares = 0
positivos = 0 
negativos = 0

for i in range(5):
    valor = int(input())
    if valor % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

    if valor > 0:
        positivos = positivos + 1
    elif valor < 0:
        negativos += 1

print(f"{pares} valor(es) par(es)")
print(f"{impares} valor(es) impar(es)")
print(f"{positivos} valor(es) positivo(s)")
print(f"{negativos} valor(es) negativo(s)")



x = int(input())

for i in range(1, x + 1):
    if i % 2 != 0:
        print(i)
        

x = int(input())

if x % 2 == 0:
    x = x + 1

for i in range(6):
    print(x)
    x += 2
    

x = int(input())
y = int(input())

# Garantir que x seja o menor e y o maior
if x > y:
    x, y = y, x

soma = 0  # acumulador para somar os ímpares

for i in range(x + 1, y):  # percorre os números entre x e y
    if i % 2 != 0:  # verifica se é ímpar
        soma += i  # soma o valor ímpar

print(soma)



n = int(input())

in_count = 0 
out_count = 0

for i in range(n):
    x = int(input())
    if 10 <= x <= 20:
        in_count += 1
    else:
        out_count += 1

print(f"{in_count} in")
print(f"{out_count} out")



n =  int(input())

for i in range(1, n + 1):
    if i % 2 == 0:
        print(f"{i}^2 = {i ** 2}")


n = int(input())

for i in range(n):
    x = int(input())
    if x == 0:
        print("NULL")
    elif x % 2 == 0 and x > 0:
        print("EVEN POSITIVE")
    elif x % 2 == 0 and x < 0:
        print("EVEN NEGATIVE")
    elif x % 2 != 0 and x > 0:
        print("ODD POSITIVE")
    else:
        print("ODD NEGATIVE")



n = int(input())

for i in range(1, 10000):
    if i % n == 2:
        print(i)

n = int(input())

for i in range(1, 11):
    print(f"{i} x {n} = {i * n}")


n = int(input())

for i in range(n):
    a, b, c = map(float, input().split())
    media = (a * 2 + b * 3 + c * 5) / 10
    print(f"{media:.1f}")


maior = 0
menor = 0

for i in range(1, 101):
    valor = int(input())
    if valor > maior:
        maior = valor
        posicao = i


n = int(input())

total_cobaias = 0
total_coelhos = 0 
total_ratos = 0 
total_sapos = 0

for i in range(n):
    entrada = input().split()
    quantia = int(entrada[0])
    tipo = entrada[1]


    total_cobaias += quantia
    if tipo == "C":
        total_coelhos += quantia
    elif tipo == "R":
        total_ratos += quantia
    elif tipo == "S":
        total_sapos += quantia

    
percentual_coelhos = (total_coelhos / total_cobaias) * 100
percentual_ratos = (total_ratos / total_cobaias) * 100
percentual_sapos = (total_sapos / total_cobaias) * 100

# saída formatada
print(f"Total: {total_cobaias} cobaias")
print(f"Total de coelhos: {total_coelhos}")
print(f"Total de ratos: {total_ratos}")
print(f"Total de sapos: {total_sapos}")
print(f"Percentual de coelhos: {percentual_coelhos:.2f} %")
print(f"Percentual de ratos: {percentual_ratos:.2f} %")
print(f"Percentual de sapos: {percentual_sapos:.2f} %")




i = 1
j = 60

while j >= 0:
    print(f"I={i} J={j}")
    i += 3
    j -= 5




j = 7
while j >= 5:
    print(f"I={i} J={j}")
    j -= 1



n = 1
while n != 0:
    n = int(input())

print("FIM")
'''



n = int(input("Digite um número: "))

positivos = 0
negativos = 0

while n != 0:
    if n > 1:
        positivos += n
    else:
        negativos += n
    n = int(input("Digite um número: "))

print(f"Soma dos positivos : {positivos}")
print(f"Soma dos negativos: {negativos}")








