# utils/code_parser.py

import ast
import streamlit as st

def render_code_explain(path):
    st.subheader("🧠 Code Explainability")

    with open(path) as f:
        tree = ast.parse(f.read())

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            st.markdown(f"### Function: `{node.name}`")
            st.code(ast.get_source_segment(open(path).read(), node))

from pathlib import Path


def parse_code_structure(file_path: str):
    """
    Parse a Python file and explain its structure using AST.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"{file_path} not found")

    source = path.read_text()
    tree = ast.parse(source)

    explanations = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            explanations.append({
                "type": "Function",
                "name": node.name,
                "description": (
                    f"Defines function `{node.name}` "
                    f"with {len(node.args.args)} parameter(s)."
                ),
                "source": ast.get_source_segment(source, node)
            })

        elif isinstance(node, ast.ClassDef):
            explanations.append({
                "type": "Class",
                "name": node.name,
                "description": (
                    f"Defines class `{node.name}` "
                    f"with {len(node.body)} method(s) / attribute(s)."
                ),
                "source": ast.get_source_segment(source, node)
            })

    return explanations
