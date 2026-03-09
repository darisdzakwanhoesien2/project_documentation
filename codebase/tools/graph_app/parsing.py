import csv
import json
import os
import sys

def parse_csv_to_json(file_path):
    """
    Parses the first row of the given CSV file and converts it to JSON.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        str: JSON string of the first row in the CSV file.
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
        
        # Convert the first row to JSON
        json_data = json.dumps(first_row, indent=4)
        return json_data

if __name__ == "__main__":
    # Path to the CSV file
    csv_file_path = "neo4j_query_table_data_2026-1-5.csv"

    try:
        json_output = parse_csv_to_json(csv_file_path)
        print("First row in JSON format:")
        print(json_output)
    except Exception as e:
        print(f"Error: {e}")