def depositar(saldo, valor, extrato, /):
    """
    Realiza um depósito na conta.
    
    Args:
        saldo: Saldo atual da conta (positional only)
        valor: Valor a ser depositado (positional only)
        extrato: Histórico de transações (positional only)
    
    Returns:
        tuple: (novo_saldo, novo_extrato)
    """
    if valor > 0:
        saldo += valor
        extrato += f'Depósito: R$ {valor:.2f}\n'
        print(f'✓ Depósito de R$ {valor:.2f} realizado com sucesso!')
    else:
        print('✗ Operação falhou! O valor informado é inválido.')

    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    """
    Realiza um saque na conta.
    
    Args:
        saldo: Saldo atual (keyword only)
        valor: Valor a sacar (keyword only)
        extrato: Histórico de transações (keyword only)
        limite: Limite por saque (keyword only)
        numero_saques: Quantidade de saques realizados (keyword only)
        limite_saques: Limite diário de saques (keyword only)
    
    Returns:
        tuple: (novo_saldo, novo_extrato, novo_numero_saques)
    """
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print('✗ Operação falhou! Você não tem saldo suficiente.')
    elif excedeu_limite:
        print(f'✗ Operação falhou! O valor do saque excede o limite de R$ {limite:.2f}.')
    elif excedeu_saques:
        print(f'✗ Operação falhou! Número máximo de saques ({limite_saques}) excedido.')
    elif valor > 0:
        saldo -= valor
        extrato += f'Saque: R$ {valor:.2f}\n'
        numero_saques += 1
        print(f'✓ Saque de R$ {valor:.2f} realizado com sucesso!')
    else:
        print('✗ Operação falhou! O valor informado é inválido.')
    
    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    """
    Exibe o extrato da conta.
    
    Args:
        saldo: Saldo atual (positional only)
        extrato: Histórico de transações (keyword only)
    """
    print('\n' + '=' * 40)
    print("EXTRATO".center(40))
    print('=' * 40)
    print("\nNão foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print('=' * 40)


def cadastrar_usuario(usuarios):
    """
    Cadastra um novo usuário no sistema.
    
    Args:
        usuarios: Lista de usuários cadastrados
    
    Returns:
        None
    """
    cpf = input('Informe o seu CPF (somente números): ')

    if filtrar_usuario(cpf, usuarios):
        print('✗ Já existe um usuário com esse CPF!')
        return
    
    nome = input('Informe seu nome completo: ')
    data_nascimento = input('Informe sua data de nascimento (dd/mm/aaaa): ')
    endereco = input('Informe seu endereço completo (logradouro, nro - bairro - cidade/UF): ')

    usuarios.append({
        'nome': nome,
        'data_nascimento': data_nascimento,
        'cpf': cpf,
        'endereco': endereco
    })
    print(f'✓ Usuário {nome} cadastrado com sucesso!')


def filtrar_usuario(cpf, usuarios):
    """
    Filtra e retorna um usuário pelo CPF.
    
    Args:
        cpf: CPF do usuário
        usuarios: Lista de usuários
    
    Returns:
        dict ou None: Dados do usuário ou None se não encontrado
    """
    usuarios_filtrados = [usuario for usuario in usuarios if usuario['cpf'] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


def criar_conta_corrente(agencia, numero_conta, usuarios):
    """
    Cria uma nova conta corrente vinculada a um usuário.
    
    Args:
        agencia: Número da agência
        numero_conta: Número da conta
        usuarios: Lista de usuários cadastrados
    
    Returns:
        dict ou None: Dados da conta criada ou None se falhar
    """
    cpf = input('Informe o CPF do usuário: ')
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print(f"✓ Conta criada com sucesso para {usuario['nome']}!")
        return {
            'agencia': agencia,
            'numero_conta': numero_conta,
            'usuario': usuario
        }
    
    print('✗ Usuário não encontrado! Cadastre o usuário para criar uma conta.')
    return None


def listar_contas(contas):
    """
    Lista todas as contas cadastradas.
    
    Args:
        contas: Lista de contas
    """
    if not contas:
        print('\n✗ Nenhuma conta cadastrada.')
        return
    
    print("\n" + "=" * 40)
    print("CONTAS CADASTRADAS".center(40))
    print("=" * 40)

    for conta in contas:
        print(f'\nAgência: {conta["agencia"]}')
        print(f'Conta: {conta["numero_conta"]}')
        print(f'Titular: {conta["usuario"]["nome"]}')
        print(f'CPF: {conta["usuario"]["cpf"]}')
        print('-' * 40)


def menu():
    """Exibe o menu principal."""
    menu_texto = """
    ========== MENU ==========
    [d] Depositar
    [s] Sacar
    [e] Extrato
    [nu] Novo usuário
    [nc] Nova conta
    [lc] Listar contas
    [q] Sair
    ==========================
    Escolha uma opção: """
    return input(menu_texto)


def main():
    """Função principal do sistema bancário."""
    LIMITE_SAQUES = 3
    AGENCIA = "0001"
    
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []
    numero_conta = 1
    
    while True:
        opcao = menu()
        
        if opcao == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)
        
        elif opcao == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )
        
        elif opcao == "e":
            exibir_extrato(saldo, extrato=extrato)
        
        elif opcao == "nu":
            cadastrar_usuario(usuarios)
        
        elif opcao == "nc":
            conta = criar_conta_corrente(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)
                numero_conta += 1
        
        elif opcao == "lc":
            listar_contas(contas)
        
        elif opcao == "q":
            print("\nObrigado por usar nosso sistema bancário!")
            break
        
        else:
            print("✗ Operação inválida! Por favor, selecione novamente a operação desejada.")


if __name__ == "__main__":
    main()