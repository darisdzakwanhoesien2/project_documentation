import streamlit as st
from models.utils import load_lesson

def show():
    course_id = st.text_input("Select Course ID (e.g., mv)")
    lesson_id = st.text_input("Select Lesson ID (e.g., l1)")

    if st.button("Load"):
        lesson = load_lesson(course_id, lesson_id)
        st.subheader(f"Lesson: {lesson['id']}")

        # Display slide/path
        if "slide_path" in lesson:
            st.markdown(f"[Slide]({lesson['slide_path']})")

        # Show code samples
        if "code_samples" in lesson:
            with open(lesson["code_samples"][0], "r") as f:
                st.code(f.read())