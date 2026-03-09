import json
import streamlit as st
from pathlib import Path

st.set_page_config(layout="wide")
st.title("🔎 Level Viewer")
st.caption("Inspect semantic documentation by level")

DOCS = Path(__file__).resolve().parents[1] / "docs"

# -------------------------------------------------
# Select path
# -------------------------------------------------
paths = sorted(
    {f.parent.relative_to(DOCS).as_posix() for f in DOCS.rglob("level_*.json")}
)

path = st.selectbox("Documentation path", paths)

# -------------------------------------------------
# Select level
# -------------------------------------------------
available_levels = sorted(
    int(p.stem.split("_")[1])
    for p in (DOCS / path).glob("level_*.json")
)

level = st.selectbox(
    "Select level",
    options=list(range(1, 8)),
    format_func=lambda x: f"Level {x}",
)

level_file = DOCS / path / f"level_{level}.json"

# -------------------------------------------------
# Render
# -------------------------------------------------
if not level_file.exists():
    st.warning(f"Level {level} not found for this path")
    st.stop()

data = json.loads(level_file.read_text(encoding="utf-8"))

st.subheader(f"📘 {path} — Level {level}")

tab1, tab2 = st.tabs(["📖 Structured View", "🧾 Raw JSON"])

with tab1:
    if isinstance(data, dict):
        for k, v in data.items():
            with st.expander(k):
                st.json(v)
    else:
        st.json(data)

with tab2:
    st.code(json.dumps(data, indent=2), language="json")
