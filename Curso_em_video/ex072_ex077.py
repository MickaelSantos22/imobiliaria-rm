lanche = ("Hambúrguer","Suco", "Pizza", "Pudim")
'''
for cont in range(0, len(lanche)):
    print(lanche[cont])

for comida in lanche:
    print(f"Eu vou comer {comida}")
print("Comi pra caramba!")

#Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte
#Seu programa deverá ler um número pelo teclado(entre 0 e 20) e monstrá-lo por extenso.

cont = ("zero", "um", "dois", "três", "quatro", "cinco",
        "seis", "sete", "oito", "nove", "dez", "onze",
        "doze", "treze", "catorze", "quinze", "dezesseis",
        "dezessete", "dezoito", "dezenove", "vinte")
while True:
    num = int(input("Digite um número entre 0 e 20: "))
    if 0 <= num <= 20:
            print(f"Você digitou o número: {cont[num]}")
    else:
        print("Número inválido.Tente novamente")
        continue

    resp = input("Quer continuar? [S/N] ").strip().upper()
    if resp == "N":
        print("Programa encerrado.")
        break



#Crie uma tupla preechida com os 20 primeiros colocados da tabela do Brasileirão, na ordem de colocação. Mostre:
#a) Apenas os 5 primeiros colocados.
#b) Os últimos 4 colocados na tabela.
#c) Uma lista com os times em ordem alfabética.
#d) Em que posição na tabela está o time do São Paulo.

times = ("Flamengo", "Palmeiras", "Cruzeiro", "Mirassol", "Fluminense",
         "Botafogo", "Bahia", "São Paulo", "Grêmio", "Bragantinho",
         "Atlético-MG", "Santos", "Corinthians", "Vasco", "Vitória",
         "Internacional", "Ceará", "Fortaleza", "Juventude", "Sport")

print("-=" *15)
print(f"Lista de times: {times}")
print("-=" *15)
print(f"Os cinco primeiros times são: {times[0:5]}")
print("-=" *15)
print(f"Os times que foram rebaixados são: {times[-4:]}") # O -4 significa que a contagem começou do 4º time contando do final.
print("-=" * 15)
print(f"Times em ordem alfabética: {sorted(times)}") #sorted significa: ordenado
print("-=" * 15)
print(f"O São Paulo está na {times.index('São Paulo')+1}ª posição.") #index faz a contagem


#Crie um programa que vai gerar cinco números aleátorios e colocar em uma tupla.
#Depois disso, mostre a listagem de números gerados e também indique o menor e o maior valor que estão na tupla.

from random import randint

numeros = (randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10))
print("Os valores sorteados foram: ", end=" ")
for n in numeros:
    print(f"{n}", end=" ")

print(f"\nO maior valor sorteado foi {max(numeros)}")
print(f"O menor valor sorteado foi: {min(numeros)}")



#Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final mostre:
#a) Quantas vezes apareceu o número 9.

#b) Em que posição foi digitado o primeiro valor 3.

#c) Quais foram os números pares.

num = (int(input("Digite um número: ")),
       int(input("Digite outro número: ")),
       int(input("Digite mais um número: ")),
       int(input("Digite o último número: ")))
print(f"Você digitou os valores: {num}")
print(f"O valor 9 apareceu {num.count(9)} vezes") #.count serve para contar algo
if 3 in num: #verifica se o número 3 aparece
    print(f"O valor 3 apareceu na {num.index(3) + 1}ª posição") #.index conta a posição em que o número apareceu
else:
    print("O número 3 não foi digitado!")
print("Os valores pares digitados foram: ", end="")
for n in num:
    if n % 2 == 0:
        print(n)



#Crie um programa que tenha uma tupla única com nomes de produtos e seus respectivos preços, na sequência.
#No final, mostre uma listagem de preços, organizando os dados em forma tabular.

listagem = ("Lápis", 1.75,
            "Borracha", 2,
            "Caderno", 15.90,
            "Estojo", 25,
            "Transferidor", 4.20,
            "Compasso", 9.99,
            "Mochila", 120.32,
            "Canetas", 22.30,
            "Livro", 34.90)
print("-" * 40)
print(f'{"LISTAGEM DE PREÇOS":^40}')
print("-" * 40)
for pos in range(0, len(listagem)):
    if pos % 2 == 0:
        print(f"{listagem[pos]:.<30}", end='')
    else:
        print(f"R${listagem[pos]:>7.2f}")
print("-" * 40)
'''



#Crie um programa que tenha uma tupla com várias palavras(não usar acentos).
#Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.

palavras = ('aprender', 'programar', 'linguagem', 'python',
            'curso', 'gratis', 'estudar', 'praticar',
            'trabalhar', 'mercado', 'programador', 'futuro')
for p in palavras:
    print(f"\nNa palavra {p} temos: ", end='')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end= " ")

