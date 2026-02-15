'''nome = input("Qual é o seu nome? ")
if nome == "Zafe": 
    print("Que nome bonito!")
elif nome == "Gusta" or nome == "Lvl 3" or nome == "Vvcw" or nome == "Rougo":
    print(f"{nome}, seu nome é muito feio")
elif nome in "Malvads" or "Fêzinha":
    print("Belo nome feminino")
else: 
    print("Seu nome é bem normal!")   
print(f"Tenha um bom dia, {nome}!")

#Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa. O Programa vai perguntar:
#o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
#Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o
#empréstimo será negado.

salário = float(input("Qual o salário do comprador: R$  "))
casa = float(input("Qual o valor da casa: R$ "))
anos = int(input("Quantos anos de financiamento: "))
prestação = casa / (anos *12)
mínimo = salário * 30/100
print(f"Para pagar uma casa de R${casa} em {anos} anos"),
print(f"A prestação será de R$ de R${prestação:.2f}")
if prestação <= mínimo:
    print("Empréstimo pode ser CONCEDIDO!")
else: 
    print("Empréstimo negado!")'''

#Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a
#base de coversão: 
#1 para binário
#2 para octal
#3 para hexadecimal

'''
num = int(input("Digite um número inteiro: "))
print("Escolha uma das bases para conversão:")
print("[ 1 ] converter para BINÁRIO")
print("[ 2 ] converter para OCTAL")
print("[ 3 ] converter para HEXADECIMAL")
opção = int(input("Sua opção: "))

if opção == 1:
    print(f"{num} convertido para BINÁRIO é igual a {bin(num)[2:]}")
elif opção == 2:
    print(f"{num} convertido para OCTAL é igual a {oct(num)[2:]}")
elif opção == 3:
    print(f"{num} convertido para HEXADECIMAL é igual a {hex(num)[2:]}")
else:
    print("Opção inválida, tente novamente...")


#Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem:
# - O primeiro valor é maior
# - O Segundo valor é maior
# - Não existe valor maior, os dois são iguais

n1 = float(input("Digite um número: "))
n2 = float(input("Digite outro: "))
if n1 > n2:
    print("O PRIMEIRO valor é maior")
elif n2 > n1:
    print ("O SEGUNDO valor é maior")
else:
    print ("Os dois valores são IGUAIS")


#Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
# - Se ele ainda vai se alistar ao serviço militar.
# - Se é a hora de se alistar.
# - Se já passou do tempo de alistamento.
# - Necessário mostrar o prazo.
from datetime import date

atual = date.today().year
nasc = int(input("Ano de nascimento: "))
idade = atual - nasc
print(f"Quem nasceu em {nasc} tem {idade} anos em {atual}")
if idade == 18:
    (print("Você tem que se alistar IMEDIATAMENTE! "))
elif idade < 18:
    saldo = 18 - idade
    print(f"Ainda faltam {saldo} anos para o alistamento")
    ano = atual + saldo
    print(f"Seu alistamento será em {ano}")
elif idade > 18:  
    saldo = idade - 18 
    print(f"Você já deveria ter se alistado há {saldo} anos")
    ano = atual - saldo
    print(f"Seu alistamento foi em {ano}")


#Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final,
#de acordo com a nota atingida:
# - Média abaixo de 5.0: Reprovado
# - Média acima entre 5.0 e 6.9: Recuperação
# - Média 7.0 ou superior: Aprovado


n1 = float(input("Digite a primeira nota: "))
n2 = float(input("Digite a segunda nota: "))
média = (n1 + n2)/2
if média <= 5.0:
    print(f"Sua média foi {média}, você está REPROVADO! ")
elif média >=5 and média < 7:
    print(f'Sua média foi {média} você está em RECUPERAÇÃO!')
elif média >= 7:
    print(f"Sua média foi {média} você está aprovado! PARABÉNS!!!")


#A confederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e
#mostre sua categoria, de acordo com a idade:
# - Até 9 anos: MIRIM
# - Até 14 anos: INFANTIL
# - Até 19 anos: JUNIOR
# - Até 25 anos: SÊNIOR
# - Acima: MASTER

from datetime import date
atual = date.today().year
nascimento = int(input("Ano de nascimento: "))
idade = atual - nascimento
print(f"O atleta possui {idade}")
if idade <= 9:
    print("Classificação: MIRIM")
elif idade <= 14:
    print("Classificação: INFANTIL")
elif idade <= 19:
    print("Classificação: JUNIOR")
elif idade <= 25:
    print("Classificação: SÊNIOR")
else:
    print("Claissificação : MASTER")


#Refaça o desafio 035 acrescentando o recurso de mostrar que tipo de triângulo será formado: 
# - Equilátero: todos os lados iguais
# - Isósceles: dois lados iguais
# - Escaleno: todos os lados diferentes

r1 = float(input("Primeiro segmento: "))
r2 = float(input("Segundo segmento: "))
r3 = float(input("Terceiro segmento: "))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print("Os segmentos acima podem formar um triângulo ", end='')
    if r1 == r2 == r3:
        print("EQUILÁTERO!")
    if r1 != r2 != r3 !=r1:
        print("ESCALENO!")
    else:
        print("ISÓSCELES!")

else: 
    print("Os segmentos acima não podem formar um triângulo!")


#Desenvolva uma lógica que leia o peso e altura de uma pessoa, calcule seu IMC e mostre seu status,
#de acordo com a tabela abaixo:

# - Abaixo de 18.5: Abaixo do peso
# - Entre 18.5 e 25: Peso ideal
# - 25 até 30: Sobrepeso
# - 30 até 40: Obesidade
# - Acima de 40: Obesidade mórbida

peso = float(input("Qual é seu peso (Kg) "))
altura = float(input("Qual é a sua altura? (m)"))
imc = peso / (altura **2)
print(f"O IMC dessa pessoa é de {imc:.1f}")
if imc < 18.5:
    print("Você está ABAIXO do PESO normal")
elif 18.5 <= imc <25:
    print("Você está na FAIXA de peso NORMAL")
elif 25 <= imc <30:
    print("Você está em SOBREPESO")
elif 30 <= imc <40:
    print("Você está em OBESIDADE!")
else:
    print("Você está em OBESIDADE MÓRBIDA! Cuidado!")


#Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal
#e condição de pagamento:

# - à vista dinheiro/cheque: 10% de desconto
# - à vista no cartão: 5% de desconto
# - em até 2x no cartão: preço normal
# - 3x ou mais no cartão: 20% de juros

print(f'{" Loja do Zafe ":=^40}')
preço = float(input("Preço das compras: R$"))
print("FORMAS DE PAGAMENTO")
print("[ 1 ] à vista dinheiro/cheque")
print("[ 2 ] à vista cartão")
print("[ 3 ] 2x no cartão")
print("[ 4 ] 3x ou mais no cartão")
opção = int(input("Qual é a opção? "))
if opção == 1:
    total = preço - (preço * 10 / 100)
elif opção == 2:
    total = preço - (preço * 5 / 100)
elif opção == 3:
    total = preço
    parcela = total / 2
    print(f"Sua compra será parcelada em 2x de R${parcela:.2f} SEM JUROS")
elif opção == 4:
    total = preço + (preço * 20 / 100)
    torparc = int(input("Quantas parcelas? "))
    parcela = total / torparc
    print(f"Sua compra será parcelada em {torparc:.2f}x de R${parcela:.2f} COM JUROS")
else:
    total = preço
    print("OPÇÃO INVÁLIDA de pagamento. Tente novamente!")

print(f"Sua compra de R${preço:.2f} vai custar R${total:.2f} no final.")
'''

# Crie um jogo de jokenpô.

from random import randint
from time import sleep

itens = ("Pedra", "Papel", "Tesoura")
computador = randint(0, 2)
print("Sua opções:")
print("[ 0 ] PEDRA")
print("[ 1 ] PAPEL")
print("[ 2 ] TESOURA")
jogador = int(input("Qual é a sua jogada? "))
print("JO")
sleep(1)
print("KEN")
sleep(1)
print("PO!!!")
sleep(1)
print("-" * 40)
print(f"Computador jogou {(itens[computador])}")
print(f"Jogador jogou {(itens[jogador])}")
print("-" * 40)
if computador == 0:
    if jogador == 0:
        print("EMPATE")
    elif jogador == 1:
        print("JOGADOR VENCE")
    elif jogador == 2:
        print("COMPUTADOR VENCE")
    else:
        print("JOGADA INVÁLIDA!")
elif computador == 1:
    if jogador == 0:
        print("COMPUTADOR VENCE")
    elif jogador == 1:
        print("EMPATE")
    elif jogador == 2:
        print("JOGADOR VENCE")
    else:
        print("JOGADA INVÁLIDA!")
elif computador == 2:
    if jogador == 0:
        print("JOGADOR VENCE")
    elif jogador == 1:
        print("COMPUTADOR VENCE")
    elif jogador == 2:
        print("EMPATE")
    else:
        print("JOGADA INVÁLIDA!")

