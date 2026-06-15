import json
usuarios = []

def salvar_dados():
    with open("usuarios.json", "w", encoding="utf-8") as arquivo:
        json.dump(
            usuarios,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

def carregar_dados():
    global usuarios

    try:
        with open("usuarios.json", "r", encoding="utf-8") as arquivo:
            usuarios = json.load(arquivo)

    except FileNotFoundError:
        usuarios = []

    except json.JSONDecodeError:
        usuarios = []

# funções
def mostrar_menu():
    print("\n===== HEALTH SCORE =====")
    print("1 - Cadastrar usuário")
    print("2 - Registrar atividade")
    print("3 - Ver status")
    print("4 - Atualizar usuário")
    print("5 - Excluir usuário")
    print("6 - Resgatar recompensa")
    print("7 - Listar usuários")
    print("8 - Sair")

def calcular_nivel(pontos):
    if pontos <= 15000:
        return "Recruta"
    elif pontos <= 35000:
        return "Guardião"
    else:
        return "Mestre"

# 1
def cadastro():
    nome = input('Digite seu nome de usuário:')
    if nome.strip() == "":
        print("Nome inválido.")
        return

    for i in usuarios:
        if nome == i['nome']:
            print('Usuario ja existente')
            return
    usuarios.append({'nome': nome, 'pontos': 0, 'nivel': 'recruta'})
    salvar_dados()

# 2
def registrar():
    nome = input('Digite seu nome de usuário:')

    for i in usuarios:
        if nome == i['nome']:
            print('\nAtividades:')
            print('1 - Check-up (+5000 pontos)')
            print('2 - Exercício (+2000 pontos)')
            print('3 - Jogos cognitivos (+1000 pontos)')

            escolha = input('Escolha qual atividade deseja registrar:')

            if escolha == '1':
                i['pontos'] += 5000
            elif escolha == '2':
                i['pontos'] += 2000
            elif escolha == '3':
                i['pontos'] += 1000
            else:
                print('Opção inválida')
                return

            i['nivel'] = calcular_nivel(i['pontos'])
            salvar_dados()

            print('Atividade registrada!')
            return
    print('Usuário não encontrado')

# 3
def status():
    nome = input('Digite o nome de usuário:')

    for i in usuarios:
        if i['nome'] == nome:
            print('\nNome:', i['nome'])
            print('Pontos:', i['pontos'])
            print('Nivel:', i['nivel'])
            return
    print('Usuário não encontrado')

# 4
def atualizar_usuario():
    nome = input("Digite o usuário: ")

    for usuario in usuarios:
        if usuario["nome"] == nome:

            novo_nome = input("Novo nome: ")

            if novo_nome:
                usuario["nome"] = novo_nome

            print("Usuário atualizado!")
            salvar_dados()
            return

    print("Usuário não encontrado.")

# 5
def excluir_usuario():
    nome = input("Digite o usuário: ")

    for usuario in usuarios:
        if usuario["nome"] == nome:

            usuarios.remove(usuario)

            salvar_dados()

            print("Usuário removido!")
            return

    print("Usuário não encontrado.")

# 6
def recompensa():
    nome = input('Digite o nome de usuário:')

    for i in usuarios:
        if i['nome'] == nome:
            print('\nRecompensas')
            print('1 - Voucher básico (5000 pontos)')
            print('2 - Desconto premium (10000 pontos)')

            escolha = input('Escolha o que quer resgatar:')

            if escolha == '1' and i['pontos'] >= 5000:
                i['pontos'] -= 5000
                i['nivel'] = calcular_nivel(i['pontos'])
                salvar_dados()
                print('Voncher resgatado!')
            elif escolha == '2' and i['pontos'] >= 10000:
                i['pontos'] -= 10000
                i['nivel'] = calcular_nivel(i['pontos'])
                salvar_dados()
                print('Desconto resgatado!')
            else:
                print('pontos insuficientes')
            return
    print('Usuário não encontrado')

# 7
def listar_usuarios():
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    for usuario in usuarios:
        print(
            f"{usuario['nome']} | "
            f"{usuario['pontos']} pontos | "
            f"{usuario['nivel']}"
        )

carregar_dados()
# interface principal
while True:
    mostrar_menu()
    try:
        opcao = input('Escolha uma opção:')
    except Exception:
        print("Erro na entrada de dados.")
        continue

    if opcao == '1':
        cadastro()
    elif opcao == '2':
        registrar()
    elif opcao == '3':
        status()
    elif opcao == '4':
        atualizar_usuario()
    elif opcao == '5':
        excluir_usuario()
    elif opcao == '6':
        recompensa()
    elif opcao == '7':
        listar_usuarios()
    elif opcao == '8':
        print('Saindo...')
        break
    else:
        print('Opção invalida')

