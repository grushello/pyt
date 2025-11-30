import csv
import json
from datetime import datetime

OUTPUT_DB = "db.json"
OUTPUT_ERR = "errors.txt"

def is_valid_flight_id(fid: str):
    return fid.isalnum() and 2 <= len(fid) <= 8

def is_valid_airport(code: str):
    return len(code) == 3 and code.isalpha() and code.isupper()

def parse_datetime(value: str):
    try:
        return datetime.strptime(value, "%Y-%m-%d %H%M")
    except Exception:
        return None

def is_positive_price(value: str):
    try:
        return float(value) > 0
    except Exception:
        return False


def parse_csv(input_file):
    valid_rows = []
    errors = []

    with open(input_file, newline='', encoding="utf-8") as f:
        reader = csv.reader(f)

        header = next(reader, None)
        line_number = 1

        for row in reader:
            line_number += 1

            # Skip empty lines
            if not row or all(not field.strip() for field in row):
                continue

            # Account for comments
            line_text = ",".join(row)
            if row[0].strip().startswith("#"):
                errors.append(f"Line {line_number}: {line_text} -> comment line, ignored for data parsing")
                continue

            if len(row) != 6:
                errors.append(f"Line {line_number}: {line_text} -> missing required fields")
                continue

            (
                flight_id,
                origin,
                destination,
                departure_datetime,
                arrival_datetime,
                price,
            ) = row

            row_errors = []

            # flight id
            if not is_valid_flight_id(flight_id):
                if len(flight_id) > 8:
                    row_errors.append("flight_id too long (more than 8 characters)")
                else:
                    row_errors.append("invalid flight_id format")

            # origin and destination
            if not origin:
                row_errors.append("missing origin field")
            elif not is_valid_airport(origin):
                row_errors.append("invalid origin code")

            if not destination:
                row_errors.append("missing destination field")
            elif not is_valid_airport(destination):
                row_errors.append("invalid destination code")

            # datetime fields
            dep_dt = parse_datetime(departure_datetime)
            arr_dt = parse_datetime(arrival_datetime)

            if dep_dt is None:
                row_errors.append("invalid departure datetime")

            if arr_dt is None:
                row_errors.append("invalid arrival datetime")

            if dep_dt and arr_dt and arr_dt <= dep_dt:
                row_errors.append("arrival before departure")

            # price
            if not is_positive_price(price):
                row_errors.append("negative price value" if price.strip().lstrip("-").replace(".", "").isdigit() else "invalid price format")

            # append results
            if row_errors:
                errors.append(f"Line {line_number}: {line_text} -> " + ", ".join(row_errors))
            else:
                valid_rows.append({
                    "flight_id": flight_id,
                    "origin": origin,
                    "destination": destination,
                    "departure_datetime": departure_datetime,
                    "arrival_datetime": arrival_datetime,
                    "price": float(price),
                })

    # db
    with open(OUTPUT_DB, "w", encoding="utf-8") as db:
        json.dump(valid_rows, db, indent=4)

    # errors
    with open(OUTPUT_ERR, "w", encoding="utf-8") as ef:
        for line in errors:
            ef.write(line + "\n")

