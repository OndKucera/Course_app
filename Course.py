import streamlit as st

# ---------------------------
# Define the Course class
# ---------------------------
class Course:
    def __init__(self, course_name, course_code, credits, capacity, instructor, enrolled_students=None):
        self.course_name = course_name
        self.course_code = course_code
        self.credits = credits
        self.capacity = capacity
        self.instructor = instructor
        self.enrolled_students = enrolled_students if enrolled_students is not None else []

    def enroll_student(self, student_name):
        if len(self.enrolled_students) < self.capacity:
            self.enrolled_students.append(student_name)
            return f"✅ {student_name} has been enrolled."
        else:
            return "⚠️ Cannot enroll — course is full!"

    def drop_student(self, student_name):
        if student_name in self.enrolled_students:
            self.enrolled_students.remove(student_name)
            return f"❌ {student_name} has been dropped."
        else:
            return f"⚠️ {student_name} is not enrolled in this course."

    def list_students(self):
        return self.enrolled_students


# ---------------------------
# Streamlit App UI
# ---------------------------
st.set_page_config(page_title="Course Manager", page_icon="🎓")

st.title("🎓 Course Management System")

# Course setup section
st.sidebar.header("Course Details")
course_name = st.sidebar.text_input("Course Name", "Computer Science 101")
course_code = st.sidebar.text_input("Course Code", "CS101")
credits = st.sidebar.number_input("Credits", min_value=1, max_value=6, value=3)
capacity = st.sidebar.number_input("Capacity", min_value=1, max_value=100, value=5)
instructor = st.sidebar.text_input("Instructor", "Dr. Smith")

# Initialize the course in Streamlit session state
if "course" not in st.session_state:
    st.session_state.course = Course(course_name, course_code, credits, capacity, instructor)

course = st.session_state.course

# Tabs for actions
tab1, tab2, tab3 = st.tabs(["➕ Enroll Student", "➖ Drop Student", "📋 List Students"])

# Enroll student tab
with tab1:
    st.subheader("Enroll a New Student")
    new_student = st.text_input("Student Name to Enroll")
    if st.button("Enroll"):
        if new_student:
            message = course.enroll_student(new_student)
            st.success(message)
        else:
            st.warning("Please enter a student name.")

# Drop student tab
with tab2:
    st.subheader("Drop a Student")
    if course.enrolled_students:
        drop_name = st.selectbox("Select a student to drop", course.enrolled_students)
        if st.button("Drop"):
            message = course.drop_student(drop_name)
            st.info(message)
    else:
        st.write("No students enrolled yet.")

# List students tab
with tab3:
    st.subheader("Currently Enrolled Students")
    students = course.list_students()
    if students:
        st.write(students)
        st.metric("Available Seats", course.capacity - len(students))
    else:
        st.write("No students enrolled yet.")

# Footer info
st.markdown("---")
st.caption("Built with ❤️ in Streamlit and Python.")
