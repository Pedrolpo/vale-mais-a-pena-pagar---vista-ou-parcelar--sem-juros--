import json
import datetime as dt
from dateutil.relativedelta import relativedelta


# Criando operador JSON
with open("data/config.json") as f:
    config = json.load(f)


def installment_date_hifen():

    data_compra = config["inf_compra"]

    dia = data_compra["dia"]
    mes = data_compra["mes"]
    ano = data_compra["ano"]

    start_date_hifen = dt.date(ano, mes, dia)

    numero_parcelas = config["inf_prestacoes"]["numero_prestacoes"]

    end_date_hifen = start_date_hifen + relativedelta(months=numero_parcelas)

    return start_date_hifen, end_date_hifen


def installment_date_slash():

    start_date_hifen, end_date_hifen = installment_date_hifen()

    start_date_slash = start_date_hifen.strftime("%d/%m/%Y")
    end_date_slash = end_date_hifen.strftime("%d/%m/%Y")

    return start_date_slash, end_date_slash


start_date_slash, end_date_slash = installment_date_slash()


def calender_days():  # dias corridos
    start_date_hifen, end_date_hifen = installment_date_hifen()

    dias_corridos = (end_date_hifen - start_date_hifen).days

    return dias_corridos
