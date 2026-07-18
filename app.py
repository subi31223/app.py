import streamlit as st
import pandas as pd
import random
from datetime import date, datetime

st.set_page_config(
    page_title="AI-Based Student Study Planner",
    page_icon="📚",
    layout="wide"
)

# ---------------- LOGIN ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.title("🔐 AI Study Planner Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "student" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

# ---------------- SIDEBAR ----------------

st.sidebar.title("👨‍🎓 Student Profile")

name = st.sidebar.text_input("Student Name")
department = st.sidebar.text_input("Department")

year = st.sidebar.selectbox(
    "Year",
    ["1st Year", "2nd Year", "3rd Year"]
)

semester = st.sidebar.selectbox(
    "Semester",
    [1,2,3,4,5,6]
)

target = st.sidebar.slider(
    "Target Percentage",
    50,
    100,
    85
)

st.title("🤖 AI-Based Student Study Planner")
st.write("Generate a Smart Personalized Study Plan")

subjects = st.text_area(
    "Subjects (comma separated)"
)

study_hours = st.number_input(
    "Study Hours Per Day",
    1,
    12,
    4
)

exam_date = st.date_input("Exam Date")

today = date.today()

days_left = (exam_date - today).days

if days_left > 0:
    st.info(f"📅 {days_left} Days Left")

priority = st.selectbox(
    "Priority Subject",
    ["Python","DBMS","AI","Maths","English","Other"]
)
st.subheader("🔔 Study Reminder")

study_time = st.time_input("Select Study Time")

st.subheader("🍅 Pomodoro Timer")

minutes = st.slider(
    "Study Session (Minutes)",
    25,
    60,
    25
)

st.info(f"Study for {minutes} minutes and take a 5-minute break.")

goal = st.text_input("🎯 Today's Goal")

if goal:
    st.success(f"Today's Goal: {goal}")

if st.button("🚀 Generate Study Plan"):

    st.balloons()

    if subjects:

        sub_list = [s.strip() for s in subjects.split(",") if s.strip()]

        each_hour = study_hours / len(sub_list)

        st.success(f"Study Plan Generated Successfully for {name}")

        st.subheader("📖 Today's Study Plan")

        plan = ""

        for sub in sub_list:

            if sub.lower() == priority.lower():

                st.write(f"⭐ {sub} - {each_hour:.1f} Hours (Priority)")

                plan += f"{sub} - {each_hour:.1f} Hours (Priority)\n"

            else:

                st.write(f"📚 {sub} - {each_hour:.1f} Hours")

                plan += f"{sub} - {each_hour:.1f} Hours\n"
            # ---------------- AI Study Tips ----------------

        st.subheader("🤖 AI Study Tips")

        if study_hours < 3:
            st.warning("Increase your study time by at least 1 hour.")

        if days_left <= 15:
            st.info("Your exam is near. Focus more on revision.")

        st.success(f"Spend extra time on {priority}.")

        # ---------------- Progress ----------------

        st.subheader("📈 Progress")

        progress = min(int((study_hours / 8) * 100), 100)

        st.progress(progress)

        # ---------------- Motivation ----------------

        quotes = [
            "Study now, Shine later!",
            "Success comes from consistency.",
            "Believe in yourself.",
            "Never stop learning."
        ]

        st.subheader("💡 Motivation")

        st.success(random.choice(quotes))

        # ---------------- Chart ----------------

        st.subheader("📊 Subject Wise Study Hours")

        df = pd.DataFrame({
            "Subject": sub_list,
            "Hours": [each_hour] * len(sub_list)
        })

        st.bar_chart(df.set_index("Subject"))
     # ---------------- Weekly Timetable ----------------

        st.subheader("🗓 Weekly Timetable")

        days = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday"
        ]

        for day in days:
            with st.expander(day):
                for sub in sub_list:
                    st.write(f"📚 {sub} - {each_hour:.1f} Hours")

        # ---------------- Notes ----------------

        st.subheader("📝 Personal Notes")

        notes = st.text_area("Write your study notes")

        if st.button("Save Notes"):
            st.success("Notes Saved Successfully!")

        # ---------------- Checklist ----------------

        st.subheader("✅ Today's Checklist")

        for sub in sub_list:
            st.checkbox(f"Completed {sub}")

        # ---------------- Download ----------------

        st.download_button(
            "📥 Download Study Plan",
            data=plan,
            file_name="StudyPlan.txt",
            mime="text/plain"
        )

        st.markdown("---")
        st.markdown("### 👩‍💻 Developed by **Subhiksha** ❤️")   