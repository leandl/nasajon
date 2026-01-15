import csv

class CSVFile:

    @staticmethod
    def read(file_path: str) -> list[dict]:
        with open(file_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)
        
    @staticmethod
    def write(file_path: str, rows: list[dict]) -> None:
        if not rows:
            return

        fieldnames = rows[0].keys()

        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=fieldnames
            )
            writer.writeheader()
            writer.writerows(rows)