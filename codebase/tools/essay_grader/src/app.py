import streamlit as st
from grader import EssayGrader
from config.grading_rubrics.gmat import GMAT_RUBRIC
import nlp_utils

st.title("📝 Essay Grading Tool")
essay = st.text_area("Paste your essay here:")

# Select test type
test_type = st.selectbox(
    "Select Test Type:",
    ["GMAT", "GRE", "Scholarship"]
)

if st.button("Grade Essay"):
    if test_type == "GMAT":
        grader = EssayGrader(rubric=GMAT_RUBRIC)
    elif test_type == "GRE":
        grader = EssayGrader(rubric=GRE_RUBRIC)  # Load from file
    else:
        grader = EssayGrader(rubric=SCHOLARSHIP_RUBRIC)

    result = grader.grade(essay)
    st.json(result)  # Display grading results
