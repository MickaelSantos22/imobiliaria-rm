'''notas = [6,8,9,3,2,4]
print(max(notas))
print(min(notas))
print(sum(notas))
print(len(notas))'''

ano = int(input("Que ano quer analisar? "))
if ano % 4 == 0:
    print(f"O ano {ano} é bissexto. ")
else:
    print(f"O ano não é bissexto. ")