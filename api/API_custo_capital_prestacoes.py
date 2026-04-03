import sgs
import json
import yfinance as yf
from utils.dates import installment_date_hifen
from utils.dates import installment_date_slash


# Criando operador JSON
with open("data/config.json") as f:
    config = json.load(f)


def validacao_escolha_tx(nome_taxa_json: str) -> str:

    try:
        tx_escolhida = next(
            i["fonte"]
            for i in config["inf_custo_capital"].values()
            if i["fonte"] == nome_taxa_json
        )

        return tx_escolhida

    except:
        raise ValueError("As taxas disponíveis são: cdi, ibov, arbitraria")


def importacao_dados(nome_taxa_json: str):

    tx_escolhida = validacao_escolha_tx(nome_taxa_json)

    start_date_hifen, end_date_hifen = installment_date_hifen()

    start_date_slash, end_date_slash = installment_date_slash()

    if tx_escolhida == "arbitraria":
        value_tx_arbitraria = float((input("Qual o valor da taxa(p.p.)?")).strip())
        return value_tx_arbitraria

    if tx_escolhida == "cdi":
        cdi_code = 12
        ts_cdi = sgs.time_serie(cdi_code, start=start_date_slash, end=end_date_slash)
        return ts_cdi

    if tx_escolhida == "ibov":
        ibov_code = "^BVSP"
        ibov = yf.download(ibov_code, start=start_date_hifen, end=end_date_hifen)
        return ibov


def main():
    pass


if __name__ == "__main__":
    main()
