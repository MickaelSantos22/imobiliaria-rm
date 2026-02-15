# Estudo de caso - Sistema de controle de estoque -

from colorama import Fore, Style, init
init(autoreset=True)

# Lista para armazenar os produtos
estoque = []

# Função para cadastrar produto
def cadastrar_produto():
    print(Fore.CYAN + "\n--- Cadastro de Produto ---")
    nome = input("Nome do produto: ")

    # Verifica duplicidade
    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            print(Fore.RED + f" O produto '{nome}' já está cadastrado no estoque.")
            return

    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: R$ "))
    except ValueError:
        print(Fore.RED + " Entrada inválida! Quantidade deve ser número inteiro e preço deve ser número decimal.")
        return

    produto = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    }
    estoque.append(produto)
    print(Fore.GREEN + f" Produto '{nome}' cadastrado com sucesso!")

# Função para listar produtos
def listar_produtos():
    print(Fore.CYAN + "\n--- Produtos no Estoque ---")
    if not estoque:
        print(Fore.YELLOW + " Estoque vazio.")
    else:
        for i, produto in enumerate(estoque, 1):
            print(Fore.WHITE + f"{i}. {produto['nome']} | "
                  f"Qtd: {produto['quantidade']} | "
                  f"Preço: R$ {produto['preco']:.2f}")

# Função para atualizar produto
def atualizar_produto():
    listar_produtos()
    if not estoque:
        return
    try:
        indice = int(input("\nDigite o número do produto que deseja atualizar: ")) - 1
        if 0 <= indice < len(estoque):
            novo_nome = input("Novo nome (ou Enter para manter): ")
            nova_quantidade = input("Nova quantidade (ou Enter para manter): ")
            novo_preco = input("Novo preço (ou Enter para manter): ")

            if novo_nome:
                estoque[indice]["nome"] = novo_nome
            if nova_quantidade:
                estoque[indice]["quantidade"] = int(nova_quantidade)
            if novo_preco:
                estoque[indice]["preco"] = float(novo_preco)

            print(Fore.GREEN + " Produto atualizado com sucesso!")
        else:
            print(Fore.RED + " Produto inválido.")
    except ValueError:
        print(Fore.RED + " Entrada inválida!")

# Função para remover produto
def remover_produto():
    listar_produtos()
    if not estoque:
        return
    try:
        indice = int(input("\nDigite o número do produto que deseja remover: ")) - 1
        if 0 <= indice < len(estoque):
            produto_removido = estoque.pop(indice)
            print(Fore.GREEN + f" Produto '{produto_removido['nome']}' removido com sucesso!")
        else:
            print(Fore.RED + " Produto inválido.")
    except ValueError:
        print(Fore.RED + " Entrada inválida!")

# Menu principal
def menu():
    while True:
        print(Fore.MAGENTA + "\n===== SISTEMA DE CONTROLE DE ESTOQUE =====")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Atualizar Produto")
        print("4. Remover Produto")
        print("5. Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            atualizar_produto()
        elif opcao == "4":
            remover_produto()
        elif opcao == "5":
            print(Fore.BLUE + " Saindo do sistema...")
            break
        else:
            print(Fore.RED + " Opção inválida! Tente novamente.")

# Executa o sistema
menu()
