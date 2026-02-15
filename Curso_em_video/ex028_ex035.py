#Condições

nome = str(input("Qual é o seu nome? "))
if nome == "Mickael":
    print("Que nome lindo você tem! ")
else:
    print("Seu nome é tão normal!")
print(f"Bom dia, {nome}")

n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
m = (n1+n2)/2
print(f"A sua média foi {m:.1f}")
if m>= 6.0:
    print("Sua média foi boa! Parabéns!")
else:
    print("Sua média foi ruim! Melhore...")


#Escreva um programa que faça o computador "Pensar" em um número inteiro entre 0 e 5 e peça para o usuário tentar descobrir

from random import randint
from time import sleep #Serve para colocar um delay

computador = randint(0, 5) #Faz o computador "PENSAR"
print("Vou pensar em um número entre 0 e 5. Tente adivinhar...")
jogador = int(input("Em que número eu pensei? ")) #Jogador tenta adivinhar
print("PROCESSANDO...")
sleep(3)
print("-=-" * 20)
print(f"Pensei no número {computador}")
print("-=-" * 20)

if jogador == computador:
    print("Parabéns! Você conseguiu me vencer!")
else:
    print(f"Ganhei! Eu pensei no número {computador} e não no {jogador}!")


#Escreva um programa que leia a velocidade de um carro. 
#Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
#A multa vai custar R$7,00 por cada km acima do limite

velocidade = float(input("Qual a velocidade do carro? "))
if velocidade > 80:
    print("Multado! Você excedeu o limite permitido que é de 80km/h")
    multa = (velocidade-80) * 7
    print(f"Você deve pagar uma multa de R${multa:.2f}")
else:
    print("Tenha um bom dia! Dirija com segurança! ")


#Crie um programa que leia um número inteiro e mostre na tela se ele é par ou ímpar

num = int(input("Digite um número: "))
resultado = num % 2
if resultado == 0:
    print(f"O número é {num} é PAR")
else:
    print(f"O número é {num} é ÍMPAR")        

#Desenvolva um programa que pergunte a distância de uma viagem em km.Calcule o preço da passagem, cobrando R$0.50 por km
#para viagens de até 200km e R$0,45 para viagens mais longas.

distância = float(input("Qual a distância da sua viagem? "))
print(f"Você está prestes a começar uma viagem de {distância}km. ")
if distância <= 200:
    preço = distância * 0.50
else:
    preço = distância * 0.45
print(f"E o preço da sua passagem será de R${preço:.2f}")       


#Faça um programa que leia um ano qualquer e mostre se ele é bissexto.

from datetime import date

ano = int(input("Que ano quer analisar? Coloque 0 para analisar o ano atual:"))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print(f"O ano {ano} é bissexto. ")
else:
    print(f"O ano {ano} não é bissexto. ") 


#Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

n1 = int(input("Primeiro valor: "))
n2 = int(input("Segundo valor: "))
n3 = int(input("Terceiro valor: "))
print("O mairor número é:", max(n1, n2, n3))
print("O menor número digitado é:", min(n1, n2, n3)) 



#Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento. 
#Para salários superiores a R$ 1.250,00, calcule um aumento de 10%
#Para os inferiores ou iguais, o aumento é de 15%

salário = float(input("Qual o valor do salário? R$ "))
if salário >= 1250:
    novo_salario = salário + (salário * 10 / 100)
    print(f"Seu novo salário é de R$ {novo_salario:.2f}")
else: 
    novo_salario = salário + (salário * 15 / 100)
    print(f"Seu novo salário é de R$ {novo_salario:.2f}") 


#Desenvolva um programa que leia o comprimento de três retas e diga ao usuário se elas podem ou não formar um triângulo

r1 = float(input("Primeiro segmento: "))
r2 = float(input("Segundo segmento: "))
r3 = float(input("Terceiro segmento: "))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print("Os segmentos acima podem formar um triângulo!")
else: 
    print("Os segmentos acima não podem formar um triângulo!")

