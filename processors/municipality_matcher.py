from difflib import get_close_matches
from utils.normalize import normalize

class MunicipalityMatcher:

    def __init__(self, municipalities: list[dict]):
        self.index = self._build_index(municipalities)
        self.keys = list(self.index.keys())

    @staticmethod
    def _build_index(municipalities: list[dict]) -> dict:
        return {normalize(m["nome"]): m for m in municipalities}

    def match(self, city_name: str) -> tuple[str, dict | None]:
        normalized = normalize(city_name)

        matches = get_close_matches(
            normalized,
            self.keys,
            n=3,
            cutoff=0.85
        )

        if not matches:
            return "NAO_ENCONTRADO", None

        if len(matches) > 1:
            return "AMBIGUO", None

        return "OK", self.index[matches[0]]
