#Nelson Arthur e Luciano Freitas - ADS 26

while True:  # mantém o menu aparecendo até o usuário escolher sair
    opcao = input("\nCentral de atendimento \n 1 - Consultar situação escolar (por média) \n 2 - Consultar etapa da matrícula (por faixa etária) \n 3 - Consultar turno recomendado (por idade e turno preferido) \n 0 - Sair \n Digite a opção que deseja: ")

    match opcao:
        case "1":
            while True:  # repete até a média ser válida
                texto = input("Digite a sua média: ").replace(",", ".")

                if not texto.replace(".", "", 1).isdigit():
                    print("Média inválida. Digite só números, tente de novo!")
                elif float(texto) > 10:
                    print("Média inválida. Ela não pode passar de 10, tente de novo!")
                else:
                    break  # média válida, sai do laço de perguntas

            media = float(texto)

            if media < 5:
                print("Reprovado")
            elif media < 7:
                print("Recuperação")
            elif media < 9:
                print("Aprovado")
            else:
                print("Aprovado com louvor")

        case "2":
            while True:  # repete até a idade ser válida
                texto = input("Digite a sua idade: ")

                if texto.isdigit():
                    break  # idade válida, sai do laço de perguntas
                print("Idade inválida. Digite só números inteiros, tente de novo!")

            idade = int(texto)

            if idade <= 5:
                print("Educação Infantil")
            elif idade <= 10:
                print("Anos iniciais")
            elif idade <= 14:
                print("Anos Finais")
            elif idade <= 17:
                print("Ensino médio")
            else:
                print("Fora da faixa de matrícula da educação básica, procure a secretaria")
        
        case "3":
            while True:  # repete até a idade ser válida
                texto = input("Digite a sua idade: ")

                if texto.isdigit():
                    break  # idade válida, sai do laço de perguntas
                print("Idade inválida. Digite só números inteiros, tente de novo!")

            idade = int(texto)

            while True: 
                turno = input("Digite o turno de preferência (manhã, tarde ou noite): ").lower()

                if turno == "manha":  
                    turno = "manhã"

                if turno == "manhã" or turno == "tarde" or turno == "noite":
                    break  
                print("Turno inválido. Escolha manhã, tarde ou noite, tente de novo!")

            if idade < 15 and turno == "noite":
                print("Quem tem menos de 15 anos não pode estudar à noite.")
                print("Turno recomendado: tarde")
            else:
                print("Turno recomendado:", turno)
        case "0":
            print("Atendimento encerrado. Até logo!")
            break 

        case _:
            print("Opção inválida. Tente novamente.")