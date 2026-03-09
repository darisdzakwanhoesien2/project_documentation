import json
import os

def load_course_data():
    """Load all courses from JSON files."""
    courses = []
    for filename in os.listdir("data/courses"):
        if filename.endswith(".json"):
            with open(f"data/courses/{filename}") as f:
                courses.append(json.load(f))
    return courses

def load_lesson(course_id, lesson_id):
    """Find a specific lesson by ID."""
    for course in load_course_data():
        if course["id"] == course_id:
            for l in course["lessons"]:
                if l["id"] == lesson_id:
                    return l