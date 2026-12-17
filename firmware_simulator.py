
import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "Practice Data.csv"
OUTPUT_FILE = BASE_DIR / "simulation_output.csv"

def simulate_firmware(record):
    value = float(record["value"])
    threshold = float(record["threshold"])

    # Assumption: value above threshold means ALERT.
    if value > threshold:
        threshold_state = "ALERT"
    else:
        threshold_state = "NORMAL"

    result = record.copy()
    result["threshold_state"] = threshold_state
    return result

def main():
    if not INPUT_FILE.exists():
        print("ERROR: Practice Data.csv was not found.")
        return

    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        print("ERROR: Input file is empty.")
        return

    results = []

    for row_number, record in enumerate(records, start=2):
        try:
            required = [
                "sample_id", "timestamp", "sensor",
                "value", "threshold", "status"
            ]

            if any(not record.get(field) for field in required):
                raise ValueError("Missing required field")

            results.append(simulate_firmware(record))

        except (ValueError, TypeError, KeyError) as error:
            print(f"Row {row_number}: INVALID - {error}")

    if results:
        with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

        print(f"Simulation completed. Valid records: {len(results)}")
        print(f"Output saved to: {OUTPUT_FILE.name}")

if __name__ == "__main__":
    main()
