import streamlit as st
import requests
import json
from pathlib import Path
from datetime import datetime

# ============================
# CONFIG
# ============================

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "phi3"

BASE_DIR = Path(__file__).parent
MD_DIR = BASE_DIR / "markdown"
DATA_DIR = BASE_DIR / "data"

CHAT_LOG_PATH = DATA_DIR / "chat_logs.json"
EXTRACT_PATH = DATA_DIR / "extracted_results.json"

MD_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

for f in [CHAT_LOG_PATH, EXTRACT_PATH]:
    if not f.exists():
        f.write_text("[]", encoding="utf-8")

# ============================
# UTILITIES
# ============================

def load_markdown():
    docs = {}
    for md in MD_DIR.glob("*.md"):
        docs[md.name] = md.read_text(encoding="utf-8")
    return docs


def call_ollama(prompt: str):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    r = requests.post(OLLAMA_URL, json=payload, timeout=120)
    r.raise_for_status()
    return r.json()["response"]


def append_json(path: Path, record: dict):
    data = json.loads(path.read_text())
    data.append(record)
    path.write_text(json.dumps(data, indent=2))


def build_context(md_docs: dict):
    combined = []
    for name, text in md_docs.items():
        combined.append(f"### {name}\n{text}")
    return "\n\n".join(combined)


# ============================
# STREAMLIT UI
# ============================

st.set_page_config(page_title="📘 Markdown Chatbot", layout="wide")
st.title("📘 Local Markdown Chatbot")
st.caption("Offline chatbot powered by Ollama + Markdown knowledge base")

md_docs = load_markdown()

if not md_docs:
    st.warning("⚠️ No markdown files found in /markdown directory.")

with st.sidebar:
    st.header("📄 Loaded Markdown Files")
    for name in md_docs.keys():
        st.write("•", name)

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []

# Session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
question = st.chat_input("Ask something about your markdown...")

if question:
    # Show user
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Build prompt
    context = build_context(md_docs)

    prompt = f"""
You are an assistant that answers strictly based on the following markdown documents.

DOCUMENTS:
{context}

QUESTION:
{question}

If relevant, structure important facts as JSON.
"""

    with st.spinner("🤖 Thinking..."):
        answer = call_ollama(prompt)

    # Show assistant
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)

    # ============================
    # SAVE LOGS
    # ============================

    timestamp = datetime.utcnow().isoformat()

    chat_record = {
        "timestamp": timestamp,
        "question": question,
        "answer": answer,
        "model": MODEL_NAME
    }

    append_json(CHAT_LOG_PATH, chat_record)

    # Optional extraction logic (simple JSON detection)
    if "{" in answer and "}" in answer:
        extract_record = {
            "timestamp": timestamp,
            "source_question": question,
            "raw_output": answer
        }
        append_json(EXTRACT_PATH, extract_record)