import streamlit as st
from pathlib import Path

st.set_page_config(layout="wide")
st.title("📚 Documentation Levels Explorer")
st.caption("Navigate semantic documentation levels (1–7)")

DOCS = Path(__file__).resolve().parents[1] / "docs"

if not DOCS.exists():
    st.error("docs/ folder not found")
    st.stop()

# -------------------------------------------------
# Discover all paths containing level_*.json
# -------------------------------------------------
paths = set()

for f in DOCS.rglob("level_*.json"):
    paths.add(f.parent.relative_to(DOCS).as_posix())

paths = sorted(paths)

if not paths:
    st.warning("No level JSONs found")
    st.stop()

path = st.selectbox("Select documentation path", paths)

# -------------------------------------------------
# Discover available levels
# -------------------------------------------------
path_dir = DOCS / path
levels = sorted(
    int(p.stem.split("_")[1])
    for p in path_dir.glob("level_*.json")
)

st.success(f"Found levels: {levels}")

st.markdown("### 📊 Available Levels")
for lvl in range(1, 8):
    if lvl in levels:
        st.markdown(f"- ✅ Level {lvl}")
    else:
        st.markdown(f"- ⛔ Level {lvl} (missing)")
