#Fatiamento 

frase = "Curso em Vídeo Python"
print(frase[::2]) #Fatiamento é uma forma de extrair partes específicas de sequências 

print(frase.count("O")) #  .count Conta quantas vezes um elemento específico aparece na sequência.
print(len(frase)) #Len Retorna o número total de elementos em uma sequência ou coleção.
print(frase.replace("Python", "Android")) #  .replace serve para substituir

#Crie um programa que leia o nome completo de uma pessoa e mostre:
#O nome com todas as letras maiúsculas
#O nome com todas as letras minúsculas
#Quantas letras ao todo(sem considerar espaços)
#Quantas letras tem o primeiro nome

nome = str(input("Digite seu nome: "))
print("Analisando seu nome...")
print(f"Seu nome em minúsculo é {nome.lower()}")
print(f"Seu nome em maiúsculo é {nome.upper()}")
print("Seu nome possui no total:", len(nome) - nome.count(" "))
print(f"Seu nome possui no total: {len(nome)}")
print(f"Seu primeiro nome tem {nome.find(" ")} letras") #find serve para encontrar algo
separa = nome.split() #.split Divide pelos espaços em branco
print(f'Seu primeiro nome é {separa[0]} e ele tem {len(separa[0])} letras')

#Faça um programa que leia um número de 0 a 9999 e mostre na tela um dos dígitos separados Ex: 1834

num = int(input("Informe um número: "))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print(f"Analisando o número {num}")
print(f"Unidade: {u}")
print(f"Dezena: {d}")
print(f"Centena: {c}")
print(f"Milhar: {m}")

#Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "Santo"

cid = str(input("Em que cidade você nasceu? ")).strip()
print(cid[:5].upper() == "SANTO")

#Crie um programa que leia o nome de uma pessoa e diga se ela tem "Silva" no nome

nome = input("Qual é o seu nome completo? ").strip().lower()
print(f"Seu nome tem 'Silva'? {'silva' in nome.lower()}")


#Faça um programa que leia uma frase pelo teclado e mostre:

#Quantas vezes aparece a letra "A"
#Em que posição aparece a primeira vez
#Em que posição ela aparece a última vez

frase = str(input("Digite uma frase: ")).upper().strip()
print(f"A letra A aparece {frase.count("A")} vezes na frase. ")
print(f"A primeira letra A apareceu na posição {frase.find("A")+1}") # .find serve para procurar a posição de algo
print(f"A última letra A apareceu na posição {frase.rfind("A")+1}")  # .rfind serve para procurar a posição a partir da direita




#Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e ultimo nome

n = str(input("Digite seu nome completo: ")).strip()
nome = n.split() #divide uma string em partes, retornando uma lista com os pedaços separados.
print("Muito prazer em te conhecer!")
print(f"Seu primeiro nome é: {nome[0]}")
print(f"Seu último nome é: {nome[-1]}")
