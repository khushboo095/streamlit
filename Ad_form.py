# import streamlit as st 
# from datetime import datetime
# min_date=datetime(1900,1,1)
# max_date=datetime.now()

# st.title("user info")

# with st.form(key="user info ",clear_on_submit=True):
#     name1=st.text_input("enter the firstname ")

#     birth_date=st.date_input("enter your birth date",min_value=min_date,max_value=max_date)
#     if birth_date:
#         age=max_date.year-birth_date.year
#         if birth_date.month>max_date.month or (birth_date.month==max_date.month and birth_date.day>max_date.date):
#             age-=1
#         st.write(f"your calculated age is {age} years")
#     submit_button1=st.form_submit_button(Lable="submit")

#     if submit_button1:
#         if not name1 or not birth_date:
#             st.warning("fill the form")
#         else:
#             st.success(f"Thank you,{name1}.your age is {age}.")
#             st.balloons()
import streamlit as st
from datetime import datetime

min_date = datetime(1900, 1, 1)
max_date = datetime.now()

st.title("User Info")

with st.form(key="user_info", clear_on_submit=True):

    name1 = st.text_input("Enter your first name")

    birth_date = st.date_input(
        "Enter your birth date",
        min_value=min_date,
        max_value=max_date
    )

    submit_button1 = st.form_submit_button("Submit")

    if submit_button1:

        age = max_date.year - birth_date.year

        if (
            birth_date.month > max_date.month
            or (
                birth_date.month == max_date.month
                and birth_date.day > max_date.day
            )
        ):
            age -= 1

        if not name1:
            st.warning("Please fill in your name.")
        else:
            st.success(f"Thank you, {name1}. Your age is {age} years.")
            st.balloons()