import streamlit as st
from models.pages import Courses, Lessons #, Questions

def main():
    st.title("OULO Course Database")
    st.sidebar.markdown("[Back to Home](https://oulo.edu)")

    # Sidebar navigation
    if st.sidebar.button("Courses"):
        Courses.show()
    elif st.sidebar.button("Lessons"):
        Lessons.show()
    elif st.sidebar.button("Quizzes"):
        Questions.show()

if __name__ == "__main__":
    main()