'''i = int(input("Início: "))
f = int(input("Fim> "))
p = int(input("Passo: "))
for c in range(i, f+1, p):
    print(c)
print("Fim")

#Faça um programa que mostre na tela uma contagem regressiva para o estouro de fogos de artifício, indo
# 10 até 0, com uma pausa de 1 seg. entre eles.

from time import sleep

for cont in range(10, -1, -1):
    print(cont)
    sleep(1)
print("Acabou!!!")
print("BUM! BUM! POOW!")


#Crie um program que mostre na tela todos os números pares que estão no intervalo entre 1 e 50.

for n in range(2, 51, 2):
    print(n, end=" ")


#Faça um programa que calcule a soma entre todos os números ímpares que são múltiplos de três e que se
# encontram no intervalo de 1 até 50.

soma = 0 
cont = 0 
for c in range(1, 501, 2):
    if c % 3 == 0:
        cont = cont + 1
        soma = soma + c
print(f"A soma de todos os {cont} valores solicitados é {soma}") 


#Refaça o desafio 009, mostrando a tabuda de um número que o usário escolher, só que agora ultilizando
# um laço for.

num = int(input("Digite um número para ver a sua tabuada: "))
for c in range(1,11):
    print(f"{num} x {c} = {num*c}")'''


#Desenvolva um programa que leia seis números inteiros e mostre a soma apenas daqueles que forem pares.
#Se o valor digitado for ímpar, desconsidere-o.

#Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final , mostre os 10 primeiros
#termos dessa progressão.

#Faça um programa que leia um número inteiro e diga se ele é ou não número primo.

#Crie um programa que leia uma frase qualquer e diga se ela é uma palíndromo, desconsiderando os espaços.

#Crie um programa que o ano de nascimento de sete pessoas. No final, mostre quantas pessoas ainda 
#não atingiram a maioridade e quantas já são maiores.

#Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi o maior e o menor peso lidos.

maior = 0
menor = 0 
for pessoas in range(1, 6):
    peso = float(input(f"Peso da {pessoas}ª pessoa: "))
    if pessoas == 1:
        maior = peso
        menor = peso
    else: 
        if peso > maior:
                maior = peso
        if peso < menor:
                menor = peso
print(f"O maior peso lido foi de {maior}Kg ")
print(f"O menor peso lido foi de {menor}Kg ")


#Desenvolva um programa que leia o nome, idade, e sexo de 4 pessoas. No final do programa, mostre:
#A média de idade do grupo.
#Qual é o nome do homem mais velho.
#Quantas mulheres têm menos de 20 anos.






