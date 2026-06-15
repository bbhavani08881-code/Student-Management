import streamlit as st
import pandas as pd
import os

st.title("Student Management System")

if not os.path.exists("students.csv"):
    df = pd.DataFrame(columns=["RollNo", "Name", "Marks"])
    df.to_csv("students.csv", index=False)

df = pd.read_csv("students.csv")

st.subheader("Student Records")
st.dataframe(df)

st.subheader("Add New Student")

roll = st.text_input("Enter Roll Number")
name = st.text_input("Enter Name")
marks = st.number_input("Enter Marks", min_value=0, max_value=100)

if st.button("Add Student"):

    if roll and name:

        new_student = pd.DataFrame({
            "RollNo": [roll],
            "Name": [name],
            "Marks": [marks]
        })

        df = pd.concat([df, new_student], ignore_index=True)

        df.to_csv("students.csv", index=False)

        st.success("Student Added Successfully!")

    else:
        st.error("Please enter Roll Number and Name.")