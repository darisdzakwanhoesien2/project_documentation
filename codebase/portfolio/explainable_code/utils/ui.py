import streamlit as st
from typing import List, Optional


def code_explain(
    *,
    title: str,
    code: str,
    language: str = "python",
    summary: str,
    steps: Optional[List[str]] = None,
    notes: Optional[List[str]] = None,
    expanded: bool = False,
):
    """
    Render a reusable code + explanation UI block.

    Parameters
    ----------
    title : str
        Title of the explanation block
    code : str
        Code snippet to display
    language : str
        Language for syntax highlighting
    summary : str
        High-level explanation (what & why)
    steps : list[str], optional
        Step-by-step explanation (how)
    notes : list[str], optional
        Extra notes, caveats, or gotchas
    expanded : bool
        Whether the block is expanded by default
    """

    with st.expander(f"🧩 {title}", expanded=expanded):

        st.markdown("### 📄 Code")
        st.code(code, language=language)

        st.markdown("### 🧠 Explanation")
        st.markdown(summary)

        if steps:
            st.markdown("### 🔍 How It Works")
            for i, step in enumerate(steps, 1):
                st.markdown(f"{i}. {step}")

        if notes:
            st.markdown("### ⚠️ Notes")
            for note in notes:
                st.markdown(f"- {note}")
