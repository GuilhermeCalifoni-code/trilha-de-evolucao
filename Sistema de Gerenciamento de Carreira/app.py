import json
import os
from models import User 

# O nosso arquivo de banco de dados
DB_FILE = "database.json"

def load_database():    
    # Verifica se o arquivo existe
    if not os.path.exists(DB_FILE):
        return [] # Se não existe, começa com lista vazia
    
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return [User(**user_data) for user_data in data]
    except json.JSONDecodeError:
        return [] # Se o arquivo estiver vazio ou com erro, começa com lista vazia

def save_database(users_list):  
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        data_to_save = [user.__dict__ for user in users_list]
        # Salva no arquivo
        json.dump(data_to_save, f, indent=4)



# carregando o que tiver no JSON
registered_users = load_database()


def register():
    """Função para cadastrar um NOVO usuário e salvar na lista."""
    print("\n======== (2) Cadastro =======")
    name = input("Qual o seu nome?\n")
    work_area = input("Qual área você quer ou está trabalhando?\n")
    
    # Pedimos todas as informações que o __init__ da classe User pede.
    age = int(input("Qual a sua idade?\n"))
    password = input("Crie uma senha: \n")
    
    # Criamos o objeto (a "instância") do usuário
    new_user = User(name=name, work_area=work_area, age=age, password=password)
    
    # Salvamos o usuário recém-criado na nossa lista
    registered_users.append(new_user)
    
    # Salva a lista atualizada no arquivo JSON
    save_database(registered_users)
    
    print(f"--- Usuário {name} cadastrado com sucesso! ---")


def login():
    """Função para verificar se um usuário existe e dar acesso ao menu principal."""
    print("\n======== (1) Entrar =======")
    name = input("Digite o seu nome: ")
    password = input("Digite a sua senha: ")

    found_user = None # Começamos assumindo que não encontramos
    
    for user in registered_users:
        # Verificamos cada usuário na lista
        if user.name == name and user.password == password:
            found_user = user
            break # Assim que acharmos paramos o loop

    # Verificamos se o 'found_user' foi preenchido
    if found_user:
        print(f"\nLogin bem-sucedido! Bem-vindo, {found_user.name}!")
        main_menu(logged_in_user=found_user)
    else:
        print("\n--- Nome ou senha incorretos. Tente novamente. ---")


def main_menu(logged_in_user):
    """O menu DEPOIS que o usuário já fez o login."""
    
    while True:
        print("\n======== Menu Principal ========")
        print(f"Usuário: {logged_in_user.name}")
        print("==============================")
        print("(1) Ver meu Perfil")
        print("(2) Adicionar Competência") 
        print("(3) Trilha de Aprendizado")
        print("(4) Area de Aprimoramento")
        print("(0) Sair (Logout)")
        print("==============================")
        
        choice = input("Digite a sua opção: ")
        
        if choice == '1':
            logged_in_user.view_profile()
        elif choice == '2':
            add_competence_menu(logged_in_user)
        elif choice == '3':
            logged_in_user.apprenticeship()
        elif choice == '4':
            logged_in_user.improvement_area()
        elif choice == '0':
            print("Fazendo logout...")
            break 
        else:
            print("Opção inválida.")
        
        # Verifica se o usuário completou tudo
        logged_in_user.completion_check()


def add_competence_menu(user):
    """Menu para adicionar competências ao usuário logado."""
    print("\n--- Adicionar Competência ---")
    print("(1) Técnica")
    print("(2) Comportamental")
    competence_type = input("Qual o tipo de competência? ")
    
    competence_added = False
    
    if competence_type == '1':
        competence_name = input("Digite o nome da competência técnica: ")
        user.add_technical_competence(competence_name)
        print(f"Competência '{competence_name}' adicionada!")
        competence_added = True
    elif competence_type == '2':
        skill_name = input("Digite o nome da competência comportamental: ")
        user.add_behavioral_skill(skill_name)
        print(f"Competência '{skill_name}' adicionada!")
        competence_added = True
    else:
        print("Tipo inválido.")

    # Só salva no JSON se algo foi realmente adicionado
    if competence_added:
        save_database(registered_users)


def initial_menu():
    """Este é o PRIMEIRO menu que o usuário vê."""
    while True:
        print("\n =========== Bem-vindo ao Sistema de Carreira ============")
        print("(1) Entrar (Login)")
        print("(2) Cadastrar (Register)")
        print("(0) Fechar Programa")
        print("=========================================================")

        choice = input("Digite a sua opção: ")

        if choice == '1':
            login()
        elif choice == '2':
            register()
        elif choice == '0':
            print("Obrigado por usar o sistema!")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    initial_menu()
