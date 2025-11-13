class User:
    def __init__(self, name, work_area, age, password, technical_competencies=None, behavioral_skills=None):
        self.name = name
        self.work_area = work_area
        self.age = age
        self.password = password
        
        # Se 'technical_competencies' for 'None' (novo usuário), cria lista vazia [].
        # Se vier do JSON (usuário salvo), usa a lista que veio do JSON.
        self.technical_competencies = technical_competencies if technical_competencies is not None else []
        self.behavioral_skills = behavioral_skills if behavioral_skills is not None else []

    # Método para adicionar Competência Técnica
    def add_technical_competence(self, competence):
        self.technical_competencies.append(competence)

    # Método para adiconar competências comportamentais
    def add_behavioral_skill(self, skill):
        self.behavioral_skills.append(skill)

    # Método para traçar o plano de aprendizado
    def apprenticeship(self):
        # Carreira pré estabelecida
        learning_paths = {
            "front-end": ["HTML", "CSS", "JavaScript", "React", "APIs", "Git/GitHub"],
            "back-end": ["Python", "Flask", "APIs", "Banco de Dados", "Docker", "Git/GitHub"],
            "data science": ["Python", "Pandas", "NumPy", "Matplotlib", "Machine Learning", "SQL"],
            "cybersecurity": ["Redes", "Linux", "Segurança de Sistemas", "Pentest", "Análise de Vulnerabilidades"],
            "devops": ["Linux", "Docker", "CI/CD", "AWS", "Monitoramento", "Git/GitHub"]
        }

        area = self.work_area.lower()

        if area not in learning_paths:
            print(f"\nAinda não temos uma trilha automática para a área: {self.work_area}.")
            return

        path = learning_paths[area]
        missing = [skill for skill in path if skill not in self.technical_competencies]

        print(f"\n======= Trilha de Aprendizado ({self.work_area}) =======")

        if missing:
            print("Próximas competências que você deve aprender:")
            for step in missing:
                print(f"- {step}")
        else:
            print("Parabéns! Você já completou todas as etapas da trilha!")
            print("\nQue tal explorar novos ramos e expandir suas habilidades?")
            print("=========================================")
            print("Escolha uma nova área para começar:")
            print("(1) Front-end")
            print("(2) Back-end")
            print("(3) Data Science")
            print("(4) Cybersecurity")
            print("(5) DevOps")
            print("(0) Voltar ao menu principal")
            print("=========================================")
            
            choice = input("Digite sua opção: ")

            if choice == '0':
                print("Voltando ao menu principal...")
                return
            
            areas_keys = {
                '1': "front-end",
                '2': "back-end",
                '3': "data science",
                '4': "cybersecurity",
                '5': "devops"
            }

            if choice in areas_keys:
                new_area = areas_keys[choice]
                print(f"\n Nova trilha selecionada: {new_area.title()}")
                print("Gerando plano automático...\n")
                
                new_path = learning_paths[new_area]
                print(f"Trilha de aprendizado ({new_area.title()}):")
                for step in new_path:
                    print(f"- {step}")
            else:
                print("Opção inválida. Voltando ao menu principal.")

        print("========================================================")

    def improvement_area(self):
        # Area de Aprimoramento 
        # Lista de competências comportamentais importantes
        paths_of_improvement = [
            "Comunicação",
            "Trabalho em equipe",
            "Liderança",
            "Gestão de tempo",
            "Proatividade",
            "Resiliência",
            "Pensamento crítico",
            "Adaptabilidade"
        ]

        # Verifica quais dessas o usuário ainda não tem
        missing = [skill for skill in paths_of_improvement if skill not in self.behavioral_skills]

        print("\n======= Área de Aprimoramento Pessoal =======")

        if missing:
            print("Competências que você pode desenvolver:")
            for skill in missing:
                print(f"- {skill}")
            print("\nDica: Trabalhe uma habilidade por semana para evolução constante!")
        else:
            print("Parabéns! Você já domina todas as competências comportamentais principais!")
            print("Que tal ajudar outras pessoas a se desenvolverem? ")

        print("============================================")

    # Método para verificar se o usuário completou tudo
    def completion_check(self):
        # Verifica se o usuário completou a trilha da área atual
        learning_paths = {
            "front-end": ["HTML", "CSS", "JavaScript", "React", "APIs", "Git/GitHub"],
            "back-end": ["Python", "Flask", "APIs", "Banco de Dados", "Docker", "Git/GitHub"],
            "data science": ["Python", "Pandas", "NumPy", "Matplotlib", "Machine Learning", "SQL"],
            "cybersecurity": ["Redes", "Linux", "Segurança de Sistemas", "Pentest", "Análise de Vulnerabilidades"],
            "devops": ["Linux", "Docker", "CI/CD", "AWS", "Monitoramento", "Git/GitHub"]
        }

        paths_of_improvement = [
            "Comunicação",
            "Trabalho em equipe",
            "Liderança",
            "Gestão de tempo",
            "Proatividade",
            "Resiliência",
            "Pensamento crítico",
            "Adaptabilidade"
        ]

        area = self.work_area.lower()
        if area not in learning_paths:
            return

        missing_tech = [t for t in learning_paths[area] if t not in self.technical_competencies]
        missing_beh = [b for b in paths_of_improvement if b not in self.behavioral_skills]

        # Se o usuário completou tudo
        if not missing_tech and not missing_beh:
            print("\n========================================================")
            print("Parabéns! Você concluiu toda a sua jornada de aprendizado.")
            print("Você dominou tanto as competências técnicas quanto as comportamentais.")
            print("Agora está pronto para novos desafios profissionais.")
            print("========================================================")

    # Método para exibir o perfil do usuario
    def view_profile(self):
        print(f"\n ======= Perfil do {self.name} =========")
        print(f"Idade: {self.age}")
        print(f"Área: {self.work_area}")
        print(f"Competências Técnicas: {', '.join(self.technical_competencies)}")
        print(f"Competências Comportamentais: {', '.join(self.behavioral_skills)}")
        print("================================")
