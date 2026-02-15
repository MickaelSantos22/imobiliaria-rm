# Manipulando listas - list

# Sempre que for trabalhar com listas, devemos usar os '[]' Ex:. ["Ana, Pedro"]

nomes = ["Ana", "Pedro"]
print (f"Lista original: {nomes}")

# O comando .append serve para adiconar à lista:
# O comando for cont in range(3)/(1,4) é uma estrutura de repetição, significa que o código será repetido 3 vezes

for cont in range(1,4):
    novo_nome = input (f"Digite um nome{cont}: ")
    nomes.append (novo_nome) 
print (f" Lista com novo nome solicitado adicionado: {nomes} ")

# while é uma estrutura de repetição, a estrutura repete até atingir determinada condição, nesse caso, até a resposta ser = não

resposta = "sim"
while resposta == "sim":
    novo_nome = input (f"Digite um nome: ")
    nomes.append (novo_nome) 
    resposta = input ("Deseja cadastrar mais um nome? [sim/não] ")
print(f"Lista adicionando n nomes: {nomes}")

#Removendo o último elemento da lista utilizamos: .pop
nomes.pop()
print(f"Removendo o último nome: {nomes}")

#Removendo um elemento qualquer, utlilizamos: .remove
nomes.remove("Pedro") 
print (f"Removendo um elemento: {nomes}")

#Verificando a existência de um elemento ou não:
nome_pesquisado = input ("Digite um nome para pesquisar: ")
if nome_pesquisado in nomes:
    print ("Nome cadastrado")
else:
    print ("Nome não cadastrado")
