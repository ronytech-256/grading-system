import streamlit as st

st.title("Ronytech Grading System 🎓")

name = st.text_input("Enter student name")

eng = st.number_input("English", 0, 100)
cre = st.number_input("CRE", 0, 100)
hist = st.number_input("History", 0, 100)
maths = st.number_input("Maths", 0, 100)

if st.button("Calculate Grade"):
    total = eng + cre + hist + maths
    average = total / 4

    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    st.success(f"Congratulations {name}!")
    st.write(f"Total: {total} / 400")
    st.write(f"Average: {average}")
    st.write(f"Grade: {grade}")
