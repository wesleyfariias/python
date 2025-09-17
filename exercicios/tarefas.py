


def gerenciador_tarefas():
    tarefas = []

    while True:
        print("\nGerenciador de Tarefas")
        print("1. Adicionar Tarefa")
        print("2. Ver Tarefas")
        print("3. Remover Tarefa")
        print("4. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            tarefa = input("Digite a tarefa a ser adicionada: ")
            tarefas.append(tarefa)
            print(f'Tarefa "{tarefa}" adicionada com sucesso!')

        elif escolha == '2':
            if not tarefas:
                print("Nenhuma tarefa para mostrar.")
            else:
                print("Tarefas:")
                for idx, tarefa in enumerate(tarefas, start=1):
                    print(f"{idx}. {tarefa}")

        elif escolha == '3':
            if not tarefas:
                print("Nenhuma tarefa para remover.")
            else:
                print("Tarefas:")
                for idx, tarefa in enumerate(tarefas, start=1):
                    print(f"{idx}. {tarefa}")
                try:
                    num = int(input("Digite o número da tarefa a ser removida: "))
                    if 1 <= num <= len(tarefas):
                        removida = tarefas.pop(num - 1)
                        print(f'Tarefa "{removida}" removida com sucesso!')
                    else:
                        print("Número inválido.")
                except ValueError:
                    print("Por favor, digite um número válido.")

        elif escolha == '4':
            print("Saindo do gerenciador de tarefas.")
            break

        else:
            print("Opção inválida. Tente novamente.")
