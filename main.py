import csv
import argparse
from pathlib import Path


def clean_column_name(name):
    return name.strip().lower().replace(" ", "_")


def clean_value(value):
    if value is None:
        return ""

    return value.strip()


def clean_csv(input_file, output_file):
    input_path = Path(input_file)
    output_path = Path(output_file)

    if not input_path.exists():
        raise FileNotFoundError("Input CSV file not found.")

    with open(input_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file has no headers.")

        original_columns = reader.fieldnames
        cleaned_columns = [
            clean_column_name(column)
            for column in original_columns
        ]

        rows = []

        for row in reader:
            cleaned_row = {}

            for original, cleaned in zip(
                original_columns, cleaned_columns
            ):
                cleaned_row[cleaned] = clean_value(row.get(original))

            # Skip completely empty rows
            if not any(cleaned_row.values()):
                continue

            rows.append(cleaned_row)

    original_count = len(rows)

    # Remove duplicate rows
    unique_rows = []
    seen = set()

    for row in rows:
        row_key = tuple(row.values())

        if row_key not in seen:
            seen.add(row_key)
            unique_rows.append(row)

    duplicate_count = original_count - len(unique_rows)

    # Replace missing values
    missing_count = 0

    for row in unique_rows:
        for column in cleaned_columns:
            if row[column] == "":
                row[column] = "N/A"
                missing_count += 1

    # Save cleaned file
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=cleaned_columns)
        writer.writeheader()
        writer.writerows(unique_rows)

    print("\n" + "=" * 40)
    print("       CSV CLEANING REPORT")
    print("=" * 40)
    print(f"Original rows      : {original_count}")
    print(f"Duplicates removed : {duplicate_count}")
    print(f"Missing values    : {missing_count}")
    print(f"Final rows        : {len(unique_rows)}")
    print(f"Output file       : {output_path}")
    print("\nCleaning completed successfully!")


def main():
    parser = argparse.ArgumentParser(
        description="Clean messy CSV files."
    )

    parser.add_argument(
        "input",
        help="Path to input CSV file"
    )

    parser.add_argument(
        "-o",
        "--output",
        default="cleaned_data.csv",
        help="Output CSV filename"
    )

    args = parser.parse_args()

    try:
        clean_csv(args.input, args.output)

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()