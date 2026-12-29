import json


def carregar():
    try:
        with open("pendencias.json", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


def salvar(pendencias):
    with open("pendencias.json", "w", encoding="utf-8") as arquivo:
        json.dump(pendencias, arquivo, ensure_ascii=False, indent=2)


def mostrar(pendencias):
    if len(pendencias) == 0:
        print("Nenhuma pendência cadastrada.")
        return
    for numero, item in enumerate(pendencias, start=1):
        print(f"{numero}. [{item['status']}] {item['descricao']} - resp.: {item['responsavel']}")

def ler_numero(mensagem):
    while True:
        texto = input(mensagem)
        try:
            return int(texto)
        except ValueError:
            print("Digite apenas números, por exemplo: 1")
            
def main():
    pendencias = carregar()

    while True:
        print("\n=== Controle de pendências ===")
        print("1 - Cadastrar pendência")
        print("2 - Listar todas")
        print("3 - Listar só as abertas")
        print("4 - Concluir pendência")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            descricao = input("Descrição: ")
            responsavel = input("Responsável: ")
            pendencias.append({
                "descricao": descricao,
                "responsavel": responsavel,
                "status": "aberta",
            })
            salvar(pendencias)
            print("Pendência cadastrada!")
        elif opcao == "2":
            mostrar(pendencias)
        elif opcao == "3":
            abertas = [item for item in pendencias if item["status"] == "aberta"]
            mostrar(abertas)
        elif opcao == "4":
            mostrar(pendencias)
            if len(pendencias) > 0:
                numero = ler_numero("Número da pendência concluída: ")
                if 1 <= numero <= len(pendencias):
                    pendencias[numero - 1]["status"] = "concluída"
                    salvar(pendencias)
                    print("Pendência concluída!")
                else:
                    print("Esse número não existe na lista.")
        elif opcao == "5":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()