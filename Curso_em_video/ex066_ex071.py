# Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando
#o usuário digitar o valor 999, que é a condição de parada. No final, mostre quantos números,
#foram digitados e qual foi a soma entre eles (desconsiderando o flag).

'''soma = 0
cont = 0
while True: #Isso é um loop infinito
    num = int(input("Digite um valor (999 para parar):"))
    if num == 999:
        break
    soma += num
    cont += 1    
print(f"A soma dos valores foi {soma} e no total foram digitados {cont} números!")


#Faça um programa que mostre a tabuada de vários números, um de cada vez, para cada valor digitado
#pelo usuário. O programa será interrompido quando o número solicitado for negativo.

while True:
    n = int(input("Quer ver a tabuada de qual valor? "))
    if n < 0:
        break
    print('-' * 30)
    for c in range (1, 11):
        print(f"{n} x {c} = {n*c}")
    print('-' * 30)
print("PROGRAMA TABUADA ENCERRADO. Volte sempre! ")


#Faça um programa que jogue par ou ímpar com o computador. O jogo só será interrompido quando o
#jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

from random import randint
v = 0
while True:
    jogador = int(input("Diga um valor: "))
    computador = randint(0, 10)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input("Par ou Ímpar? [P/I]")).strip().upper()[0]
    print(f"Você jogou {jogador} e o computador {computador}. Total de {total}")
    print("Deu par" if total % 2 == 0 else 'DEU ÍMPAR')
    if tipo == "P":
        if total % 2 == 0:
            print("Você VENCEU")
            v += 1
        else: 
            print("Você PERDEU")
            break
    elif tipo == "I":
        if total % 2 == 1:
            print("Você VENCEU")
            v += 1
    else:
        print("Você PERDEU")
        break
    print("Vamos jogar novamente...")
print(f"GAME OVER! Você venceu {v} vezes.")


# Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa cadastrada, o programa
#deverá perguntar se o usuário quer ou não continuar. No final, mostre:


# Quantas pessoas tem mais de 18 anos.
# Quantos homens foram cadastrados.
# Quantas mulheres tem menos de 20 anos.

print("-" * 20)
print("CADASTRE UMA PESSOA")
print("-" * 20)
tot18 = toth = 0
while True:
    idade = int(input("Idade: "))
    sexo = ' '
    while sexo not in "MF":
        sexo = input("Sexo: [M/F] ").strip().upper()[0]
        if idade >= 18:
            tot18 += 1
        if sexo == "M":
            toth += 1
    resp = ' '
    while resp not in "SN":
        resp = input("Quer continuar? [S/N]: ").strip().upper()[0]

    if resp == "N":
        break
print(f"Total de pessoas com mais de 18 anos: {tot18}")
print(f"Ao todo temos {toth} homens cadastrados")



#crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário
#vai continuar. No final, mostre:

#Qual é o total gasto na compra.
#Quantos produtos custam mais de R$ 1000.
#Qual é o nome do produto mais barato.

cont = 0
menor = 0
totmil = 0
total = 0
barato = ''
while True:
    produto = input("Nome do produto: ")
    preço = float(input("Preço: R$ "))
    cont += 1
    total += preço
    if preço > 1000:
        totmil += 1
    if cont == 1 or preço < menor:
        menor = preço
        barato = produto
   

    resp = ' '
    while resp not in 'SN':
        resp = input("Quer continuar [S/N] ").strip().upper()[0]
    if resp == "N":
        break
print(f'{"Fim do programa":-^40}')
print(f"O total da compra foi R$ {total:.2f}")
print(f"{totmil} produto(s) custaram mais de R$1000.00 reais")
print(f"O produto mais barato foi {barato} que custou R$ {menor:.2f} reais ")
'''

#Crie um programa que simule o funcionamento de um caixa eletrônico. No início, pergunte ao
#usuário qual será o valor sacado (número inteiro) e o programa vai informar quantas cédulas
#de cada valor serão entregues.

#obs:. considere que o caixa possui cédulas de 50, 20, 10 e 1

print("=" * 30)
print(f'{"BANCO DO ZAFE":^30}')
print("=" * 30)
valor = int(input("Que valor você vai sacar? R$: "))
total = valor
ced = 50
totced = 0
while True:
    if total >= ced:
        total -= ced
        totced += 1
    else:
        if totced > 0:
            print(f"Total de {totced} cédulas de R${ced}")
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        totced = 0
        if total == 0:
            break
print("=" * 30)
print("Volte sempre ao BANCO DO ZAFE! Tenha um bom dia!")

