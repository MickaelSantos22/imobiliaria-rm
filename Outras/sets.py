# Manipulando conjuntos - sets se criam entre chaves: {}

usuarios = {"ana", "maria", "ana"}

# .add é usado para adicionar
usuarios.add("felipe")
print (usuarios)

usuario_digitado = input("Digite seu usuário: ")
if usuario_digitado in usuarios:
    print(f"Usuário cadastrado!")
else:
    print(f"Usuário não cadastrado!")

novos_usuarios = {"felipe", "Pedro", "Marcos"}

print(usuarios)
print(novos_usuarios)

todos_usuarios = usuarios.union(novos_usuarios)
print(f"união: {todos_usuarios}")

usuarios_comuns = usuarios.intersection(novos_usuarios)
print(f"Interseção: {usuarios_comuns}")

usuarios_diferentes = usuarios.difference(novos_usuarios)
print(f"Diferença: {usuarios_diferentes}")