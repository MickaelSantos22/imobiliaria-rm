'''galera = list()
dado = list()
totmai = 0
totmen = 0
for c in range(0, 3):
    dado.append(input("Nome: "))
    dado.append(int(input("Idade: ")))
    galera.append(dado[:])
    dado.clear()

for p in galera:
    if p[1] >= 21:
        print(f"{p[0]} é maior de idade.")
        totmai += 1
    else:
        print(f"{p[0]} é menor de idade")
        totmen += 1

print(f"Temos {totmai} maiores e {totmen} menores de idade.")'''

lista = [7, 14, 21, 28, 35, 42]

for i in range(-2, 4):
    print(lista[i])