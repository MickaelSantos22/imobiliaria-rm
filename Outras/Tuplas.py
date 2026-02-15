#Manipulando tuplas - tuple

cores = ("vermelha", "azul", "amarelo")
print (f"Meu carro é {cores[2]}")

#len serve para contar quantos itens existem em uma sequência ou coleção.
qtd = len(cores)
print(f"Tenho {qtd} de opções de cores")

#.count serve para contar quantas vezes um valor específico aparece dentro de uma lista ou string.
cor = input("Digite uma cor: ")
if cor in cores:
    qtd_cor = cores.count(cor)
    print (f"Temos {qtd_cor} tipo de {cor}")

# if cor in cores = "Se cor existir em cores"
if cor in cores:
    print (f"A cor {cor} existe na loja")
else:
    print (f"A cor {cor} não existe na loja")

aluno = ("Mickael", 10, 5)

nome, nota1, nota2, = aluno
media = (nota1 + nota2) / 2
print (f"O aluno {nome} com as notas {nota1} e {nota2} está com a média {media}")