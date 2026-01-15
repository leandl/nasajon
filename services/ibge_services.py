import requests

IBGE_API_URL = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

class IBGEServices:

    @staticmethod
    def get_municipalities():
        response = requests.get(IBGE_API_URL, timeout=30)
        response.raise_for_status()
        data = response.json()

        return data
