from utils.csv import CSVFile

from services.ibge_services import IBGEServices

from processors.municipality_matcher import MunicipalityMatcher
from processors.result_processor import ResultProcessor
from processors.statistics_calculator import StatisticsCalculator


INPUT_FILE = "input.csv"
OUTPUT_FILE = "resultado.csv"


input_rows = CSVFile.read(INPUT_FILE)

try:
    all_municipalities = IBGEServices.get_municipalities()
    api_error = False
except Exception:
    all_municipalities = []
    api_error = True

matcher = MunicipalityMatcher(all_municipalities)
processor = ResultProcessor(matcher, api_error)

results = processor.process(input_rows)

CSVFile.write("resultado.csv", results)

stats = StatisticsCalculator.calculate(results)

print(stats)