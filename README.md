# Career Learning Path — Python CLI

> Academic exercise · Python, JSON persistence and skills mapping.

Este é um projeto de console em Python que simula um sistema de gerenciamento de carreira e aprendizado. Usuários podem se cadastrar, definir sua área de atuação (ex: back-end, front-end) e registrar suas competências técnicas e comportamentais.

O sistema então fornece trilhas de aprendizado personalizadas, indicando quais habilidades faltam para completar a formação naquela área, além de sugerir aprimoramentos em habilidades comportamentais.

✨ Funcionalidades
Autenticação de Usuário: Sistema completo de Cadastro (register) e Login (login).

Persistência de Dados: As informações dos usuários são salvas e carregadas do arquivo database.json, permitindo que os dados persistam entre as execuções do programa.

Perfil de Usuário: Cada usuário pode visualizar seu perfil, que inclui nome, idade, área de atuação e listas de competências.

Adição de Competências: Usuários podem adicionar dinamicamente novas competências, separadas por "Técnicas" e "Comportamentais".

Trilha de Aprendizado (Técnica): Com base na work_area (área de trabalho) do usuário, o sistema compara as habilidades que ele possui com uma trilha pré-definida e mostra o que ainda falta aprender.

Área de Aprimoramento (Comportamental): O sistema também sugere soft skills (como "Comunicação", "Liderança") que o usuário pode desenvolver.

Verificação de Conclusão: O sistema parabeniza o usuário quando ele completa todas as etapas das trilhas técnica e comportamental.

📂 Estrutura do Projeto
A estrutura de arquivos do projeto é organizada da seguinte forma:

GS2 PCAP/
│
├── __pycache__/     # Diretório de cache do Python
├── app.py           # Ponto de entrada da aplicação (menus, login, cadastro)
├── models.py        # Define a classe 'User' e os métodos de lógica de negócio
├── database.json    # Arquivo usado como banco de dados para salvar usuários
└── GS2_PCAP.py      # (Arquivo do projeto, app.py é o principal)
Detalhes dos Arquivos Principais
app.py: Este é o arquivo principal que deve ser executado. Ele controla o fluxo da aplicação, exibindo o menu inicial (Login/Cadastro) e o menu principal (para usuários logados). Ele também gerencia o carregamento (load_database) e salvamento (save_database) dos dados no database.json.

models.py: Este arquivo contém a classe User, que serve como modelo para os objetos de usuário. Toda a lógica de negócio—como adicionar competências (add_technical_competence), gerar a trilha de aprendizado (apprenticeship), e sugerir aprimoramentos (improvement_area)—está contida nos métodos desta classe.

database.json: Este arquivo armazena os perfis dos usuários em formato JSON. Ele é criado e atualizado automaticamente pelo app.py.

🚀 Como Executar
Certifique-se de ter o Python 3 instalado em sua máquina.

Baixe ou clone os arquivos do projeto para uma pasta local.

Abra um terminal e navegue até a pasta onde os arquivos estão localizados.

Execute o arquivo app.py:

Bash

python app.py
O menu inicial aparecerá no terminal, permitindo que você se cadastre ou entre no sistema.

🛠️ Tecnologias Utilizadas
Python 3

Módulo json (Nativo do Python, para persistência de dados)

Módulo os (Nativo do Python, para verificar a existência do arquivo de banco de dados)
