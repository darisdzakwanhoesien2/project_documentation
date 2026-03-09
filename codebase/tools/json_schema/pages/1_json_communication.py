import streamlit as st
import json

# Path to the JSON file
JSON_FILE = "/Users/darisdzakwanhoesien/.lmstudio/conversations/1769625046138.conversation.json"

def load_json_data():
    with open(JSON_FILE, "r") as f:
        return json.load(f)

# Load and display JSON data
data = load_json_data()
st.title("Conversation Track Data")
st.json(data)  # Simple JSON viewer

# Optional: Pretty-print for better readability
if st.checkbox("Show formatted JSON"):
    st.code(json.dumps(data, indent=2))
