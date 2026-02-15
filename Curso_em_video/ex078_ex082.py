'''num = [2, 5, 9, 1]
num[2] = 3
num.append(7) #Insere o valor no final
num.insert(2,0) #Insere o valor em determinado posição
num.sort(reverse=True)#Coloca os valores na ordem
num.remove(2)
num.pop(2)
print(num)
print(f"Essa lista tem {len(num)} elementos")'''

'''valores = []
valores.append(5)
valores.append(9)
valores.append(4)

for c, v in enumerate(valores):
    print(f"Na posição {c} encontrei o valor {v}!")
print("cheguei ao final da lista.")'''

#Faça um programa que leia 5 valores numéricos e guarde-os em uma lista.
#No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.

'''listanum = []
maior = 0
menor = 0
for c in range(0, 5):
    listanum.append(int(input(f"Digite um valor para a posição {c}: ")))
    if c == 0:
        maior = menor = listanum[c]
    else:
        if listanum[c] > maior:
            maior = listanum[c]
        if listanum[c] < menor:
            menor = listanum[c]

print(f"Você digitou os valores: {listanum}")
print(f"O maior valor digitado foi: {maior} nas posições ", end="")
for i, v in enumerate(listanum):
    if v == maior:
        print(f"{i}...", end="")
print()
print(f"O menor valor digitado foi: {menor} nas posições ", end="")
for i, v in enumerate(listanum):
    if v == menor:
        print(f"{i}...", end="")
print()'''


#Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma uma lista.
#Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores únicos digitados
#em ordem crescente.

'''números = list()
while True:
    n = int(input("Digite um valor: "))
    if n not in números:
        números.append(n)
        print("Valor adicionado com sucesso...")
    else:
        print("Valor duplicado! Não vou adicionar...")
    r = input("Quer continuar? [S/N] ")
    if r in "Nn":
        break
print("-=" * 30)
números.sort()
print(f"Você digitou os valores {números}")'''


#Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de
#inserção (sem usar o sort())
#No final, mostre a lista ordenada na tela.
'''
lista = []
for c in range (0, 5):
    n = int(input("Digite um valor: "))
    if c == 0 or n > lista[-1]:
        lista.append(n)
    else:
        pos = 0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos, n)
                break
            pos += 1
print('-=' * 30)
print(f"Os valores digitados em ordem foram {lista}")
'''



#Crie um programa que vai ler vários números e colocar em uma lista. Depois disso, mostre:
#A) Quantos números foram digitados.
#B) A lista de valores, ordenada de forma decrescente.
#C) Se o valor 5 foi digitado e está ou não na lista.
'''
valores = []
while True:
    valores.append(int(input("Digite um valor: ")))
    resp = str(input("Quer continuar? [S/N]"))
    if resp in 'Nn':
        break

print(f"Você digitou {len(valores)} valores. ")
valores.sort(reverse=True)
print(f"Os valores em ordem decrescente são: {valores}")
if 5 in valores:
    print("O valor 5 faz parte da lista!")
else:
    print("O valor 5 não foi encontrado na lista!")
'''

#Crie um programa que vai ler vários números e colocar em uma lista.

#Depois disso, crie duas listas extras que vão conter apenas os valores pares e os valores ímpares digitados, respectivamente.

#Ao final, mostre o conteúdo das três listas geradas.

num = list()
pares = list()
ímpares = list()
while True:
    num.append(int(input("Digite um número: ")))
    resp = input("Quer continuar? [S/N]")
    if resp in "Nn":
        break
for i, v in enumerate(num):
    if v % 2 == 0:
        pares.append(v)
    elif v % 2 == 1:
        ímpares.append(v)
print(f"A lista completa é {num}")
print(f"A lista de pares é {pares}")
print(f"A lista de ímpares é {ímpares}")


