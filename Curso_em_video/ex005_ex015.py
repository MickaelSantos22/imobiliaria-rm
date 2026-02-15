# n1 = int(input("Digite um valor: "))
# n2 = int(input("Digite outro valor: "))
# s = n1 + n2
# sub = n1 - n2
# m = n1 * n2
# d = n1 / n2
# di = n1 // n2
# e = n1 ** n2
# print(f"A Soma é: {s}, a subtração é: {sub}, a multiplicação é: {m}, as divisões são:{d} e {di} e a exponenciação é: {e}")

#Exercícios:

#Faça um programa que leia um número na tela com o seu sucessor e antecessor:

n1 = int(input("Digite um número: "))
print(f"O sucessor de {n1} é {n1+1} e o antecessor é {n1-1}.")

#Crie um algoritmo que leia o seu número e mostre o seu dobro, triplo e raiz quadrada:

n = int(input("Digite um número: "))
print (f"O dobro de {n} é: {n*2}\nO triplo é: {n*3}\ne a sua raiz quadrada é: {n**(1/2):.2f} ")


#Desenvolva um progrma que leia as duas notas de um aluno, calcule a sua média:

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
m = (n1+n2)/2

print(f"Sua média é {m}")

#Escreva um programa que leia um valor convertido em centímetros e milímetros:

medida = float(input("Uma distância em metros: "))
cm = medida * 100
mm = medida * 1000
print(f"A medida de {medida}m corresponde a {cm:.0f}cm e {mm:.0f}mm ")

#Faça um programa que leia um número inteiro qualquer e mostre a sua tabuada:

num = int(input("Digite um número para ver sua tabuada: "))
print("-"* 12)
print(f"{num} x 1 = {num*1}")
print(f"{num} x 2 = {num*2}")
print(f"{num} x 3 = {num*3}")
print(f"{num} x 4 = {num*4}")
print(f"{num} x 5 = {num*5}")
print(f"{num} x 6 = {num*6}")
print(f"{num} x 7 = {num*7}")
print(f"{num} x 8 = {num*8}")
print(f"{num} x 9 = {num*9}")
print(f"{num} x 10 = {num*10}")
print("-"* 12)
#Crie um programa que leia quanto dinheiro a pessoa tem na carteira e mostre quantos dólares ela pode comprar:

real = int(input("Quanto dinheiro você tem na carteira? R$"))
dolar = real / 5.43
print (f"Com R${real:.2f} você pode comprar US$ {dolar:.2f} ")

#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta,
#necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m quadrados:
larg = float(input("Largura da parede: "))
alt = float(input("Altura da parede: "))
area = larg * alt
tinta = area / 2
print(f"Sua parede tem a dimensão de {larg} x {alt} e sua área é de {area}m²")
print(f"Para pintar essa parede, você precisará de {tinta}l de tinta.")

#Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto:

preco = float(input("Qual é o preço do produto? R$"))
novo = preco - (preco * 5/100)
print(f"O preço que custava R${preco}, na promoção com desconto de 5% vai custar R${novo}")

#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento:

salario = float(input("Qual é o valor do salário? R$ "))
novo = salario + (salario * 15/100)
print(f"Seu salário que era no valor de R${salario}, com o aumento de 15%, passa a ser R${novo}")

#Faça um programa que converta uma temperatura digitada em ºC e converta para ºF

c = float(input("Informe a temperatura em ºC: "))
f = 9*c / 5 + 32
print(f"A temperatura de {c}ºC corresponde a {f}ºF!")

#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a
#quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro
#custa R$60 por dia e R$0,15 por Km rodado.

dias = int(input("Quantos dias alugados? "))
km = float(input("Quantos Km rodados? "))
pago = (dias * 60) + (km * 0.15)
print(f"O total de dias a pagar é de R${pago:.2f}")