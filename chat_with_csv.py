"""Chat with CSV rows: totals you can trace back to the lines."""
from __future__ import annotations
import csv
from io import StringIO

class CsvChat:
    def __init__(self) -> None:
        self.rows: list[dict[str, str]] = []
    def load(self, text: str) -> int:
        table = list(csv.DictReader(StringIO(text)))
        if not table or None in table[0]:
            raise ValueError("headered csv required")
        self.rows = table
        return len(table)
    def sum_where(self, metric: str, column: str | None = None, equals: str | None = None) -> dict:
        if not self.rows or metric not in self.rows[0]:
            raise ValueError("unknown metric")
        if column is not None and column not in self.rows[0]:
            raise ValueError("unknown filter column")
        matched = []
        for row in self.rows:
            if column is None or row[column] == equals:
                matched.append(row)
        if not matched:
            raise LookupError("no rows matched")
        try:
            total = sum(float(row[metric]) for row in matched)
        except ValueError as exc:
            raise ValueError("metric column must be numeric") from exc
        return {"total": total, "rows": matched}

def main() -> None:
    chat = CsvChat()
    chat.load("region,amount\nEU,10\nUS,5\n")
    print(chat.sum_where("amount", "region", "EU")["total"])

if __name__ == "__main__":
    main()
