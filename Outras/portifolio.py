#Portfólio - Sistema de Gerenciamento de Eventos Universitários

from colorama import Fore, Style, init
init(autoreset=True)

# Estrutura de dados
eventos = {}

# Função para cadastro de evento:
def cadastrar_evento():
    nome = input(Fore.CYAN + "Digite o nome do evento: ").strip()
    if nome in eventos:
        print(Fore.RED + f"O evento '{nome}' já está cadastrado!")
        return
    
    data = input(Fore.CYAN + "Digite a data do evento (dd/mm/aaaa): ").strip()
    descricao = input(Fore.CYAN + "Digite a descrição do evento: ").strip()
    vagas = int(input(Fore.CYAN + "Digite o número máximo de participantes: "))

    eventos[nome] = {
        "data": data,
        "descricao": descricao,
        "vagas": vagas,
        "inscritos": []
    }
    print(Fore.GREEN + f"Evento '{nome}' cadastrado com sucesso!")

# Função para atualização de evento:
def atualizar_evento():
    nome = input(Fore.CYAN + "Digite o nome do evento que deseja atualizar: ").strip()
    if nome not in eventos:
        print(Fore.RED + f"O evento '{nome}' não foi encontrado.")
        return
    
    print(Fore.MAGENTA + f"Atualizando informações do evento '{nome}':")
    nova_data = input(Fore.CYAN + "Digite a nova data (ou pressione Enter para manter a atual): ").strip()
    if nova_data:
        eventos[nome]["data"] = nova_data

    nova_descricao = input(Fore.CYAN + "Digite a nova descrição (ou pressione Enter para manter a atual): ").strip()
    if nova_descricao:
        eventos[nome]["descricao"] = nova_descricao

    novas_vagas = input(Fore.CYAN + "Digite o novo número de vagas (ou pressione Enter para manter o atual): ").strip()
    if novas_vagas:
        eventos[nome]["vagas"] = int(novas_vagas)

    print(Fore.GREEN + f"Evento '{nome}' atualizado com sucesso!")

# Função para visualização de eventos:
def visualizar_eventos():
    if not eventos:
        print(Fore.YELLOW + "Nenhum evento cadastrado no momento.")
        return
    
    print(Fore.MAGENTA + "--- Eventos Disponíveis ---")
    for nome, dados in eventos.items():
        vagas_restantes = dados["vagas"] - len(dados["inscritos"])
        print(Fore.CYAN + f"Evento: {nome}")
        print(f"  Data: {dados['data']}")
        print(f"  Descrição: {dados['descricao']}")
        print(f"  Vagas disponíveis: {vagas_restantes}/{dados['vagas']}")
        print("-" * 40)

# Função para inscrição de participante:
def inscrever_participante():
    nome_evento = input(Fore.CYAN + "Digite o nome do evento em que deseja inscrever alguém: ").strip()
    if nome_evento not in eventos:
        print(Fore.RED + f"O evento '{nome_evento}' não foi encontrado.")
        return
    
    evento = eventos[nome_evento]
    if len(evento["inscritos"]) >= evento["vagas"]:
        print(Fore.RED + f"O evento '{nome_evento}' já atingiu o limite de participantes.")
        return

    participante = input(Fore.CYAN + "Digite o nome do participante que deseja inscrever: ").strip()
    if participante in evento["inscritos"]:
        print(Fore.RED + f"O participante '{participante}' já está inscrito neste evento.")
        return

    evento["inscritos"].append(participante)
    print(Fore.GREEN + f"Participante '{participante}' inscrito com sucesso no evento '{nome_evento}'!")

# Função para visualização de evento inscrições:
def visualizar_inscricoes():
    nome_evento = input(Fore.CYAN + "Digite o nome do evento para visualizar os inscritos: ").strip()
    if nome_evento not in eventos:
        print(Fore.RED + f"O evento '{nome_evento}' não foi encontrado.")
        return
    
    evento = eventos[nome_evento]
    if not evento["inscritos"]:
        print(Fore.YELLOW + f"Não há inscritos no evento '{nome_evento}'.")
        return
    
    print(Fore.MAGENTA + f"--- Inscritos no evento '{nome_evento}' ---")
    for inscrito in evento["inscritos"]:
        print(Fore.CYAN + f"- {inscrito}")

# Função para exclusão de evento:
def excluir_evento():
    nome = input(Fore.CYAN + "Digite o nome do evento que deseja excluir: ").strip()
    if nome not in eventos:
        print(Fore.RED + f"O evento '{nome}' não foi encontrado.")
        return
    
    del eventos[nome]
    print(Fore.GREEN + f"Evento '{nome}' excluído com sucesso!")

# Menu
def menu():
    while True:
        print(Fore.MAGENTA + "\n--- Sistema de Gerenciamento de Eventos ---")
        print("1. Cadastrar evento")
        print("2. Atualizar evento")
        print("3. Visualizar eventos")
        print("4. Inscrever participante")
        print("5. Visualizar inscrições")
        print("6. Excluir evento")
        print("7. Sair")
        
        opcao = input(Fore.CYAN + "Escolha uma opção: ")

        if opcao == "1":
            cadastrar_evento()
        elif opcao == "2":
            atualizar_evento()
        elif opcao == "3":
            visualizar_eventos()
        elif opcao == "4":
            inscrever_participante()
        elif opcao == "5":
            visualizar_inscricoes()
        elif opcao == "6":
            excluir_evento()
        elif opcao == "7":
            print(Fore.YELLOW + "Saindo do sistema...")
            break
        else:
            print(Fore.RED + "Opção inválida, tente novamente!")

# Executar o sistema
menu()
