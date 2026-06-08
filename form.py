import streamlit as st
import pandas as pd

st.title("Streamlit Form")

with st.form(key="simple_form"):

    st.subheader("Text Input")
    name = st.text_input("Enter your name")
    feedback = st.text_area("Provide your feedback")

    st.subheader("Date and Time Inputs")
    dob = st.date_input("Select your date of birth")
    time = st.time_input("Choose a preferred time")

    st.subheader("Selectors")
    choice = st.radio(
        "Choose an option",
        ["Option 1", "Option 2"]
    )

    gender = st.selectbox(
        "Select your gender",
        ["Male", "Female", "Other"]
    )

    slider_value = st.select_slider(
        "Select a range",
        options=[1, 2, 3, 4]
    )

    st.subheader("Toggle & Checkboxes")
    notifications = st.checkbox("Receive notifications")
    toggle_value = st.toggle("Enable Dark Mode")

    submit_button = st.form_submit_button(label="Submit")

if submit_button:
    st.success("Form submitted successfully!")
    st.write(f"Hello, {name}")
    st.write("Feedback:", feedback)
    st.write("Date of Birth:", dob)
    st.write("Preferred Time:", time)
    st.write("Choice:", choice)
    st.write("Gender:", gender)
    st.write("Slider Value:", slider_value)
    st.write("Notifications:", notifications)
    st.write("Dark Mode:", toggle_value)