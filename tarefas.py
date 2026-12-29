try:
    with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
        tarefas = [linha.strip() for linha in arquivo if linha.strip()]
        
except FileNotFoundError:
    tarefas = []
while True:
    print("\n=== Lista de tarefas ===")
    print("1 - Adicionar tarefa")
    print("2 - Ver tarefas")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nova = input("Digite a tarefa: ")
        tarefas.append(nova)
        with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
            for tarefa in tarefas:
                arquivo.write(tarefa + "\n")
        print("Tarefa adicionada!")
    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa ainda.")
        else:
            for numero, tarefa in enumerate(tarefas, start=1):
                print(f"{numero}. {tarefa}")
    elif opcao == "3":
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente de novo.")