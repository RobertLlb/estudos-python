import requests


def buscar_cotacoes():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
    resposta = requests.get(url, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


def main():
    try:
        dados = buscar_cotacoes()
    except requests.RequestException as erro:
        print(f"Não consegui buscar as cotações: {erro}")
        return

    print("=== Cotações agora ===")
    for chave in ["USDBRL", "EURBRL", "BTCBRL"]:
        moeda = dados[chave]
        nome = moeda["name"]
        preco = float(moeda["bid"])
        variacao = float(moeda["pctChange"])
        print(f"{nome}: R$ {preco:,.2f} ({variacao:+.2f}% hoje)")


if __name__ == "__main__":
    main()