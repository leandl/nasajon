class StatisticsCalculator:

    @staticmethod
    def calculate(results: list[dict]) -> dict:
        total_municipios = len(results)
        total_ok = 0
        total_nao_encontrado = 0
        total_erro_api = 0
        pop_total_ok = 0

        region_population_sum = {}
        region_count = {}

        for row in results:
            status = row["status"]

            if status == "OK":
                total_ok += 1

                population = int(row["populacao_input"])
                pop_total_ok += population

                region = row["regiao"]

                if region not in region_population_sum:
                    region_population_sum[region] = 0
                    region_count[region] = 0

                region_population_sum[region] += population
                region_count[region] += 1

            elif status == "NAO_ENCONTRADO" or status == "AMBIGUO":
                total_nao_encontrado += 1

            elif status == "ERRO_API":
                total_erro_api += 1

        average_by_region = {}
        for region in region_population_sum:
            average_by_region[region] = (
                region_population_sum[region] / region_count[region]
            )

        return {
            "total_municipios": total_municipios,
            "total_ok": total_ok,
            "total_nao_encontrado": total_nao_encontrado,
            "total_erro_api": total_erro_api,
            "pop_total_ok": pop_total_ok,
            "medias_por_regiao": average_by_region
        }