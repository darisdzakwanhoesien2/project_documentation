import streamlit as st
from models.utils import load_course_data

def show():
    courses = load_course_data()  # Load from JSON files
    st.header("Available Courses")

    for course in courses:
        with st.expander(course["title"]):
            st.write(f"ID: {course['id']}")
            for lesson in course["lessons"]:
                if "slide_path" in lesson:
                    st.markdown(f"- [Lesson]({lesson['slide_path']})")