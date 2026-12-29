import csv


def ler_gastos(caminho):
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        return list(leitor)


def total_por_categoria(gastos):
    totais = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        valor = float(gasto["valor"])
        totais[categoria] = totais.get(categoria, 0) + valor
    return totais


def main():
    gastos = ler_gastos("gastos.csv")
    totais = total_por_categoria(gastos)
    total_geral = sum(totais.values())

    print("=== Relatório de gastos ===")
    for categoria, total in sorted(totais.items(), key=lambda item: item[1], reverse=True):
        percentual = (total / total_geral) * 100
        print(f"{categoria}: R$ {total:.2f} ({percentual:.1f}%)")

    print(f"\nTotal geral: R$ {total_geral:.2f}")


if __name__ == "__main__":
    main()