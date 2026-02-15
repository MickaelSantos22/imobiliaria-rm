# Estudo de caso - Sistema de controle de estoque -

estoque = []

def adicionar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    quantidade = int(input("Quantidade em estoque: "))

    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            print("Produto já existe no estoque!")
            return
    
    estoque.append({"nome": nome, "preco": preco, "quantidade": quantidade})
    print("Produto adicionado com sucesso!")

def atualizar_produto():
    nome = input("Digite o nome do produto para atualizar: ")
    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            produto["preco"] = float(input("Novo preço: "))
            produto["quantidade"] = int(input("Nova quantidade: "))
            print("Produto atualizado com sucesso!")
            return
    print("Produto não encontrado.")

def excluir_produto():
    nome = input("Digite o nome do produto para excluir: ")
    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            estoque.remove(produto)
            print("Produto removido com sucesso!")
            return
    print("Produto não encontrado.")

def visualizar_estoque():
    if not estoque:
        print("Estoque vazio.")
    else:
        print(" Estoque Atual:")
        for produto in estoque:
            print(f"- {produto['nome']} | Preço: R${produto['preco']:.2f} | Quantidade: {produto['quantidade']}")

while True:
    print("\n=== Sistema de Controle de Estoque ===")
    print("1. Adicionar produto")
    print("2. Atualizar produto")
    print("3. Excluir produto")
    print("4. Visualizar estoque")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_produto()
    elif opcao == "2":
        atualizar_produto()
    elif opcao == "3":
        excluir_produto()
    elif opcao == "4":
        visualizar_estoque()
    elif opcao == "5":
        print("Saindo do sistema... Até logo!")
        break
    else:
        print("Opção inválida, tente novamente.")
