import json
import sgs
from utils.dates import installment_date_slash

with open("data/config.json") as f:
    config = json.load(f)


def validate_inflation_date_period(func):

    def validate():
        ipca = func()

        numero_parcelas = config["inf_prestacoes"]["numero_prestacoes"]

        if len(ipca) < numero_parcelas:
            raise IndexError(
                "Os dados devem ser ex-post, entre start_date até a data final da prestação."
            )

        return ipca

    return validate


@validate_inflation_date_period
def inflation_date_period():

    start_date_slash, end_date_slash = installment_date_slash()

    ipca_code = 433
    ipca = sgs.time_serie(ipca_code, start=start_date_slash, end=end_date_slash)

    return ipca
