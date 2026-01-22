import csv
import json
import sys

def detect_type(value, current_type):
    if value == "":
        return current_type

    if current_type == "string":
        return "string"

    if any(c.isalpha() for c in value):
        return "string"

    if "." in value:
        return "float"

    return "int"

def analyze_csv(file_path):
    metadata = {}

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for field in reader.fieldnames:
            metadata[field] = {
                "data_type": "int",
                "max_length": 0,
                "special_characters": set()
            }

        for row in reader:
            for field, value in row.items():
                value = value.strip()

                # detect data type
                metadata[field]["data_type"] = detect_type(
                    value,
                    metadata[field]["data_type"]
                )

                # max length
                metadata[field]["max_length"] = max(
                    metadata[field]["max_length"],
                    len(value)
                )

                # special characters
                for ch in value:
                    if not ch.isalnum():
                        metadata[field]["special_characters"].add(ch)

    # convert sets to list for JSON
    for field in metadata:
        metadata[field]["special_characters"] = list(
            metadata[field]["special_characters"]
        )

    return metadata

if __name__ == "__main__":
    
    if len(sys.argv) < 2:
        print("Usage: python metadata.py <csv_file>")
        sys.exit(1)

    csv_file = sys.argv[1]
    result = analyze_csv(csv_file)

    print("\n--- METADATA ---")
    for k, v in result.items():
        print(k, ":", v)

    with open("metadata_output.json", "w") as f:
        json.dump(result, f, indent=4)

    print("\nMetadata saved to metadata_output.json")