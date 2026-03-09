import csv
import json
import sys

def parse_csv_with_json(file_path, num_rows=2):
    """
    Parses the first `num_rows` rows of a CSV file containing JSON data in one or more columns.
    
    Args:
        file_path (str): Path to the CSV file.
        num_rows (int): Number of rows to process.
    
    Returns:
        list: A list of dictionaries representing the parsed data.
    """
    parsed_data = []

    # Increase the field size limit to handle large fields
    csv.field_size_limit(sys.maxsize)

    try:
        with open(file_path, mode='r', encoding='utf-8') as csv_file:
            reader = csv.DictReader(csv_file)
            for i, row in enumerate(reader):
                if i >= num_rows:
                    break
                parsed_row = {}
                for key, value in row.items():
                    try:
                        # Attempt to parse JSON fields
                        parsed_row[key] = json.loads(value)
                    except json.JSONDecodeError:
                        # If not JSON, keep the original value
                        parsed_row[key] = value
                parsed_data.append(parsed_row)
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    return parsed_data

def dump_to_json(data, output_file):
    """
    Dumps parsed data into a JSON file.
    
    Args:
        data (list): Parsed data to be dumped.
        output_file (str): Path to the output JSON file.
    """
    try:
        with open(output_file, mode='w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4)
        print(f"Data successfully dumped into {output_file}")
    except Exception as e:
        print(f"An error occurred while dumping data to JSON: {e}")

if __name__ == "__main__":
    # Path to the CSV file
    csv_file_path = "neo4j_query_table_data_2026-1-5.csv"
    
    # Path to the output JSON file
    output_json_file = "output.json"
    
    # Parse the first 2 rows of the CSV file
    data = parse_csv_with_json(csv_file_path, num_rows=2)
    
    # Dump the parsed data into a JSON file
    dump_to_json(data, output_json_file)