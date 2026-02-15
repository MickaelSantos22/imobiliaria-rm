'''
#Faça um progrma que leia o sexo de uma pessoa, mas só aceite os valores 'M' ou 'F'.Caso esteja errado, peça para digitar novamente

sexo = input("Informe seu sexo: [M/F] ").strip().upper()
while sexo not in ["M", "F"]:
    sexo = input("Dados inválidos. Por favor, informe seu sexo: ").strip().upper()
print(f"Sexo {sexo} registrado com sucesso!")


#Melhore o jogo do desafio 028 onde o computador vai pensar em um número de entre 0 e 10. Só que agora o jogador vai tentar
#adivinhar até acertar, mostrando no final quantos palpites foram necessários para vencer

from random import randint
computador = randint(0, 10)
print("Sou seu computador... Acabei de pensar em número entre 0 e 10.")
print("Tente adivinhar qual foi: ")
acertou = False
palpites = 0
while not acertou:
    jogador = int(input("Qual é seu palpite? "))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print("Mais... Tente mais uma vez.")
        elif jogador > computador:
            print("Menos... Tente mais uma vez.")
print(f"Acertou com {palpites} tentativas. Parabéns!!!")
'''

#Crie um programa que leia dois valores e mostre um menu na tela
'''
from time import sleep

n1 = int(input("Digite um valor: "))
n2 = int(input("Segundo valor: "))
opção = 0
while opção != 5:
    print("""   [ 1 ] somar
    [ 2 ] multiplicar
    [ 3 ] maior
    [ 4 ] novos números
    [ 5 ] sair do programa""")
    opção = int(input(">>>>>> Qual é a sua opção? "))
    if opção == 1:
        print(f"A soma entre {n1} e {n2} é {n1 + n2} ")
    elif opção == 2:
        print(f"O produto entre {n1} e {n2} é {n1 * n2}")
    elif opção == 3:
        if n1 > n2:
            maior = n1
        else:
            maior = n2
        print(f"Entre {n1} e {n2} o maior valor é {maior}")
    elif opção == 4:
        print("Informe os números novamente:")
        n1 = int(input("Digite um valor: "))
        n2 = int(input("Segundo valor: "))
    elif opção == 5:
        print("Finalizando...")
    else:
        print("Opção inválida. Tente novamente.")
    print("-------" * 10)
    sleep(2)
print("Fim do programa! Volte sempre!")


#Faça um programa que leia um número qualquer e mostre o seu fatorial

n = int(input("Digite um número para calcular o seu fatorial: "))
c = n 
f = 1
while c > 0:
    print(f"{c}", end='')
    print(" x " if c > 1 else " = ", end="")
    f *= c
    c -= 1
print(f"{f}")


#Refaça o desafio 051

print("Gerador de PA")
print("-=" * 10)
primeiro = int(input("Primeiro termo: "))
razão = int(input("Razão de PA: "))
termo = primeiro
cont = 1
while cont <= 10:
    print(f"{termo} >> ", end="")
    termo += razão
    cont += 1


#Melhore o deafio 061


print("Gerador de PA")
print("-=" * 10)
primeiro = int(input("Primeiro termo: "))
razão = int(input("Razão de PA: "))
termo = primeiro
cont = 1
total = 0
mais = 10
while mais != 0:
    total = total + mais
    while cont <= total:
        print(f"{termo} >> ", end="")
        termo += razão
        cont += 1
    print("PAUSA")
    mais = int(input("Quantos termos você quer mostrar a mais? "))
print("FIM")


#Escreva um programa que leia um número n inteiro qualquer e mostre na tela os n primeiros elementos de uma sequência de Fibonacci

print("-" * 30)
print("Sequência de Fibonacci")
print("-" * 30)
n = int(input("Quantos termos você quer mostrar? "))
t1 = 0
t2 = 1
print("~" * 30)
print(f"{t1} >> {t2}", end="")
cont = 3
while cont <= n:
    t3 = t1 + t2
    print(f" >> {t3}", end="")
    t1 = t2
    t2 = t3
    cont += 1
print("Fim ")
print("~" * 30)


#Crie um programa que leia vários números inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999
#No final mostre quantos números foram digitados e qual foi a soma entre eles

num = 0
cont = 0
soma = 0
num = int(input("Digite um número [999 para parar]: "))
while num != 999:
    soma += num
    cont += 1 
    num = int(input("Digite um número [999 para parar]: "))
print(f"Você digitou {cont} numéros e soma entre eles foi {soma} ")


#Crie um programa que leia vários números inteiros pelo teclado. No final da execução, mostre a média entre todos os valores 
#e qual foi o maior e o menor valores lidos. O programa deve perguntar ao usuário se ele quer ou não continuar a digitar

resp = "S"
media = quant = soma = maior = menor = 0
while resp in "Ss":
    num = int(input("Digite um número: "))
    soma += num
    quant += 1
    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = input("Quer continuar? [S/N] ").upper().strip()[0]
media = soma/quant
print(f"Você digitou {quant} números e a média foi {media}")
print(f"O maior número foi {maior} e o menor número foi {menor}")
print("ACABOU, PO**4!!!")

'''

n = s = 0
while True:
    n = int(input("Digite um número: "))
    if n == 999:
        break
    s += n
print(f"A soma vale {s}")

 