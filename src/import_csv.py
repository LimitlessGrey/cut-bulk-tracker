"""One-time script to import historical data from a CSV file."""
import csv
from datetime import datetime
from database import upsert_log

CSV_PATH = "./Yazio_Data.csv"


def parse_value(value, parser):
    value = value.strip()
    if not value:
        return None
    return parser(value)


def parse_row(row):
    log_date = datetime.strptime(row["date"].strip(), "%Y-%m-%d").date()

    data = {
        "weight": parse_value(row["weight"], float),
        "ingested_calories": parse_value(row["ingested_calories"], int),
        "protein_g": parse_value(row.get("protein_g", ""), float),
        "carbs_g": parse_value(row.get("carbs_g", ""), float),
        "fat_g": parse_value(row.get("fat_g", ""), float),
        "training_done": parse_value(row.get("training_done", ""), lambda x: bool(int(x))),
        "steps": parse_value(row.get("steps", ""), int),
    }

    data = {k: v for k, v in data.items() if v is not None}
    return log_date, data


def main():
    inserted = 0
    updated = 0
    errors = []

    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):
            try:
                log_date, data = parse_row(row)
                result = upsert_log(log_date, data)
                if result == "inserted":
                    print(f"  Line {line_num}: {log_date} inserted.")
                    inserted += 1
                else:
                    print(f"  Line {line_num}: {log_date} updated.")
                    updated += 1
            except Exception as e:
                errors.append(f"Line {line_num}: {e}")

    print(f"\n=== Summary ===")
    print(f"Inserted: {inserted}")
    print(f"Updated:  {updated}")
    print(f"Errors:   {len(errors)}")
    for err in errors:
        print(f"  {err}")


if __name__ == "__main__":
    main()