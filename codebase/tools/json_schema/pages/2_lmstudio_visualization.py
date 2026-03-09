import json
import streamlit as st

# Path to the JSON file
conversation_file = "/Users/darisdzakwanhoesien/.lmstudio/conversations/1769625046138.conversation.json"

# Load and display the JSON data in Streamlit
with open(conversation_file, "r") as f:
    data = json.load(f)

st.title("Conversation Track Data")
st.json(data)  # Displays the JSON structure interactively

# Optionally: Extract specific parts (e.g., messages)
if "messages" in data and isinstance(data["messages"], list):
    st.subheader("Sample Messages:")
    for i, msg in enumerate(data["messages"][:5]):  # Show first 5
        st.write(f"**Message {i+1}:**")
        st.json(msg)
