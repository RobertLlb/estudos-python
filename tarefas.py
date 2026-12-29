def carregar_tarefas():
    try:
        with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
            return [linha.strip() for linha in arquivo if linha.strip()]
    except FileNotFoundError:
        return []


def salvar_tarefas(tarefas):
    with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
        for tarefa in tarefas:
            arquivo.write(tarefa + "\n")


def mostrar_tarefas(tarefas):
    if len(tarefas) == 0:
        print("Nenhuma tarefa ainda.")
    else:
        for numero, tarefa in enumerate(tarefas, start=1):
            print(f"{numero}. {tarefa}")


def main():
    tarefas = carregar_tarefas()

    while True:
        print("\n=== Lista de tarefas ===")
        print("1 - Adicionar tarefa")
        print("2 - Ver tarefas")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nova = input("Digite a tarefa: ")
            tarefas.append(nova)
            salvar_tarefas(tarefas)
            print("Tarefa adicionada!")
        elif opcao == "2":
            mostrar_tarefas(tarefas)
        elif opcao == "3":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()