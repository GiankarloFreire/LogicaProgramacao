def cadastrar_usuario():
    
    print("\n---Cadastro de usuario---")

    nome = input("Nome: ")
    nascimento = input("Data de nascimento: ")
    email = input("Email: ")
    login = input("Login: ")
    senha = input("Senha: ")
    genero = input("Gênero: ")

    with open("usuarios.csv", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{nome}; {nascimento}; {email}; {login}; {senha}; {genero}\n")

    print("Usuário Cadastrado com sucesso!")



while True:
    print("===menu===")
    print("1 - para novo usuário")
    print("2 - sair")

    x = input("Escolha uma opção: ")

    if x== "1":
        cadastrar_usuario()

    elif x == "2":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida! Tente novamente!")