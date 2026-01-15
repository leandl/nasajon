from processors.municipality_matcher import MunicipalityMatcher

class ResultProcessor:

    def __init__(self, matcher: 'MunicipalityMatcher', api_error: bool):
        self.matcher = matcher
        self.api_error = api_error

    def process(self, input_rows: list[dict]) -> list[dict]:
        results = []

        for row in input_rows:
            city = row["municipio"]
            population = row["populacao"]

            if self.api_error:
                results.append({
                    "municipio_input": city,
                    "populacao_input": population,
                    "municipio_ibge": "",
                    "uf": "",
                    "regiao": "",
                    "id_ibge": "",
                    "status": "ERRO_API"
                })
                continue

            status, matched_city = self.matcher.match(city)

            if status != "OK":
                results.append({
                    "municipio_input": city,
                    "populacao_input": population,
                    "municipio_ibge": "",
                    "uf": "",
                    "regiao": "",
                    "id_ibge": "",
                    "status": status
                })
                continue

            uf = matched_city["microrregiao"]["mesorregiao"]["UF"]

            results.append({
                "municipio_input": city,
                "populacao_input": population,
                "municipio_ibge": matched_city["nome"],
                "uf": uf["sigla"],
                "regiao": uf["regiao"]["nome"],
                "id_ibge": matched_city["id"],
                "status": "OK"
            })

        return results
