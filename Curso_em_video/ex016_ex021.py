import math  #Importação completa, com todos os módulos

num = int(input("Digite um número: "))
raiz = math.sqrt(num) #sqrt = raiz quadrada
print(f"A raiz de {num} é igual a: {raiz}")

#Ou

from math import sqrt #Importação apenas do módulo sqrt
num1 = int(input("Digite um outro número: "))
raizz = sqrt(num1)
print(f"A raiz quadrada de {num1} é: {raizz}")

import random #Importação de numeros aleatórios
num2 = random.randint(1, 10)
print(num2)

import emoji
print(emoji.emojize("Olá, Mundo 😎"))

#Crie um programa que leia um númeor real qualquer e mostre na tela a sua porção inteira.

from math import trunc #trunc pega apenas a parte interia do número

num = float(input("Digite um valor: "))
print(f"O valor digitado foi {num} e sua porção inteira é: {trunc(num)}")

#Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triangulo, tbm da hipotenusa

from math import hypot #hypot calcula a hipotenusa

co = float(input("Comprimento do cateto oposto: "))
ca = float(input("Comprimento do cateto adjacente: "))
hi = hypot(co, ca)
print(f"A hipotenusa vai medir: {hi:.2f}")

#Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente

import math

an = float(input("Digite o ângulo que você deseja: "))
seno = math.sin(math.radians(an))
cosseno = math.cos(math.radians(an))
tangente = math.tan(math.radians(an))
print(f"O ângulo de {an} tem o seno de {seno:.2f}")
print(f"O ângulo de {an} tem o cosseno de {cosseno:.2f}")
print(f"O ângulo de {an} tem a tangente de {tangente:.2f}")


#Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele ele,
#lendo o nome deles e escrevendo o nome do escolhido

from random import choice

n1 = input("Primeiro aluno: ")
n2 = input("Segundo aluno: ")
n3 = input("Terceiro aluno: ")
n4 = input("Quarto aluno: ")
lista = [n1, n2, n3, n4] #Em listas sempre devo usar -[]-
escolhido = choice(lista)
print(f"O aluno escolhido foi: {escolhido} ")


#O mesmo professor quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o
#nome dos quatros alunos e mostre a ordem sorteada

from random import shuffle

n1 = input("Primeiro aluno: ")
n2 = input("Segundo aluno: ")
n3 = input("Terceiro aluno: ")
n4 = input("Quarto aluno: ")
lista = [n1, n2, n3, n4] #Em listas sempre devo usar -[]-
shuffle(lista)
print("A ordem de apresentação será: ")
print(lista)

#Faça um programa que abra e reproduza um aúdio de um arquivo mp3.

import pygame
pygame.init()
pygame.mixer.music.load('Fairy Tail - Abertura 1 - Snow Fairy (Completa em(MP3_70K)')
pygame.mixer.music.play()
input()
pygame.event.wait()