import csv
import json
import os
import sys

def parse_csv_to_nested_json(file_path, output_file):
    """
    Parses the first row of the given CSV file and exports it as nested JSON.

    Args:
        file_path (str): Path to the CSV file.
        output_file (str): Path to the output JSON file.

    Returns:
        None
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    # Increase the field size limit to handle large fields
    csv.field_size_limit(sys.maxsize)

    with open(file_path, mode='r', encoding='utf-8') as csv_file:
        reader = csv.DictReader(csv_file)
        first_row = next(reader, None)  # Get the first row
        if first_row is None:
            raise ValueError("The CSV file is empty.")
        
        # Parse the "data" field if it contains a stringified JSON
        if "data" in first_row:
            try:
                first_row["data"] = json.loads(first_row["data"])
            except json.JSONDecodeError:
                print("Warning: 'data' field is not a valid JSON string. Skipping parsing.")

        # Create a nested JSON structure
        nested_json = {
            "metadata": {
                "description": "Parsed first row of the CSV file",
                "source_file": os.path.basename(file_path)
            },
            "data": first_row
        }

        # Write the nested JSON data to the output file
        with open(output_file, mode='w', encoding='utf-8') as json_file:
            json.dump(nested_json, json_file, indent=4)

        print(f"Nested JSON data has been exported to {output_file}")

if __name__ == "__main__":
    # Path to the CSV file
    csv_file_path = "neo4j_query_table_data_2026-1-5.csv"
    # Path to the output JSON file
    output_json_file = "output.json"

    try:
        parse_csv_to_nested_json(csv_file_path, output_json_file)
    except Exception as e:
        print(f"Error: {e}")