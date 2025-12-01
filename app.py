import os

restaurantes = [
    {'Nome': 'PIZZARIA', 'Categoria': 'CAFÉ', 'Ativo': True},
    {'Nome': 'TGI', 'Categoria': 'SEI LÁ', 'Ativo': False},
]

def limpar_tela():
    # No Windows usa 'cls', no Linux/Mac usa 'clear'
    os.system('cls' if os.name == 'nt' else 'clear')

def Mostrando_O_Nome():
    print(r"""
ooooooooooo   ooooooo8 ooooo 
88  888  88 o888    88  888  
    888     888    oooo 888  
    888     888o    88  888  
   o888o     888ooo888 o888o 
                             """)

def cadastras_novo_restaurante():
    limpar_tela()
    print(" Cadastrando novo restaurante")
    nome_do_restaurante = input("Digite o nome do restaurante: ").strip()
    categoria_do_restaurante = input("Digite a categoria do restaurante: ").strip()

    if not nome_do_restaurante:
        print(" Nome inválido! Tente novamente.")
        input("\nPressione ENTER para voltar ao menu...")
        return

    novosdados = {
        'Nome': nome_do_restaurante.upper(),
        'Categoria': categoria_do_restaurante.upper(),
        'Ativo': True
    }

    restaurantes.append(novosdados)
    print(f'\n Restaurante "{nome_do_restaurante}" cadastrado com sucesso!')
    input("\nPressione ENTER para voltar ao menu...")

def listar_restaurantes():
    limpar_tela()
    print(" Listando restaurantes\n")

    if not restaurantes:
        print("Nenhum restaurante cadastrado ainda.")
    else:
        print(f'{"NOME":<20} | {"CATEGORIA":<15} | STATUS')
        print('-' * 50)
        for restaurante in restaurantes:
            nome = restaurante["Nome"]
            categoria = restaurante["Categoria"]
            ativo = 'Ativo ' if restaurante["Ativo"] else 'Inativo '
            print(f'{nome:<20} | {categoria:<15} | {ativo}')

    input("\nPressione ENTER para voltar ao menu...")

def ativacao_do_restaurante():
    limpar_tela()
    print(" Ativar / Desativar restaurante\n")
    nome_do_restaurante = input("Digite o nome do restaurante: ").strip().upper()

    encontrado = False
    for restaurante in restaurantes:
        if restaurante['Nome'] == nome_do_restaurante:
            encontrado = True
            restaurante['Ativo'] = not restaurante['Ativo']
            status = 'Ativo ' if restaurante['Ativo'] else 'Inativo '
            print(f'\n Status do restaurante "{restaurante["Nome"]}" alterado para: {status}')
            break

    if not encontrado:
        print("\n Restaurante não encontrado.")

    input("\nPressione ENTER para voltar ao menu...")

def finalizar_app():
    limpar_tela()
    print("Fechando o aplicativo...")

def exibirops():
    print("────────── MENU ──────────")
    print("1 - Cadastrar restaurante")
    print("2 - Listar restaurantes")
    print("3 - Ativar/Desativar restaurante")
    print("4 - Sair")
    print("──────────────────────────")

def ops():
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))

        if opcao_escolhida == 1:
            cadastras_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            ativacao_do_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
            return False  # sinaliza para parar o loop do main
        else:
            print("Opção inválida!")
            input("\nPressione ENTER para tentar novamente...")
    except ValueError:
        print("Digite apenas números!")
        input("\nPressione ENTER para tentar novamente...")

    return True  # continua no app

def main():
    continuar = True
    while continuar:
        limpar_tela()
        Mostrando_O_Nome()
        exibirops()
        continuar = ops()

if __name__ == '__main__':
    main()
