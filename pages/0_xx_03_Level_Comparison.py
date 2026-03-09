import json
import streamlit as st
from pathlib import Path

st.set_page_config(layout="wide")
st.title("🧪 Level Comparison")
st.caption("Compare the same level across projects")

DOCS = Path(__file__).resolve().parents[1] / "docs"

paths = sorted(
    {f.parent.relative_to(DOCS).as_posix() for f in DOCS.rglob("level_*.json")}
)

col1, col2 = st.columns(2)

with col1:
    path_a = st.selectbox("Path A", paths)

with col2:
    path_b = st.selectbox("Path B", paths, index=1 if len(paths) > 1 else 0)

level = st.selectbox("Level", range(1, 8))

file_a = DOCS / path_a / f"level_{level}.json"
file_b = DOCS / path_b / f"level_{level}.json"

if not file_a.exists() or not file_b.exists():
    st.warning("Selected level missing in one or both paths")
    st.stop()

data_a = json.loads(file_a.read_text())
data_b = json.loads(file_b.read_text())

c1, c2 = st.columns(2)

with c1:
    st.subheader(path_a)
    st.json(data_a)

with c2:
    st.subheader(path_b)
    st.json(data_b)
