import streamlit as st
import json
from pydantic import BaseModel, Field
from typing import Any, Dict, List

def extract_schema(data: Any) -> Dict[str, Any]:
    """Recursively extracts schema from a JSON-like object."""
    if isinstance(data, dict):
        return {
            "type": "object",
            "properties": {k: extract_schema(v) for k, v in data.items()},
            "additionalProperties": False,
        }
    elif isinstance(data, list):
        return {"type": "array", "items": extract_schema(data[0]) if data else None}
    elif isinstance(data, str):
        return {"type": "string"}
    elif isinstance(data, int) or isinstance(data, float):
        return {"type": "number"}
    elif isinstance(data, bool):
        return {"type": "boolean"}
    elif data is None:
        return {"type": "null"}
    else:
        # Fallback for other types (e.g., custom objects)
        return {"type": "any"}

def display_schema(schema: Dict[str, Any], indent=0):
    """Pretty-print the schema recursively."""
    st.write("Schema Structure:")
    st.code(json.dumps(schema, indent=4), language="json")

# --- Streamlit UI ---
st.title("JSON Schema Extractor with Streamlit")
uploaded_file = st.file_uploader("Upload a JSON file", type=["json"])

if uploaded_file:
    try:
        json_data = json.load(uploaded_file)
        schema = extract_schema(json_data)
        display_schema(schema)
    except Exception as e:
        st.error(f"Error processing JSON: {e}")
else:
    st.info("Upload a JSON file to see its schema.")

