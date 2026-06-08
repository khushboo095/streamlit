# import streamlit as st
# min_value=st.slider("set min ",0,50,24)
# slider_value=st.slider("slider",min_value,100,min_value)


import streamlit as st
# if"slider" not in st.session_state:
#     st.session_state.slider=25

# min_value=st.slider("set min ",0,50,24)
# st.session_state.slider=st.slider("slider",min_value,100, st.session_state.slider)



# if "checkbox" not in st.session_state:
#     st.session_state.checkbox=False
# def toggle_input():
#     st.session_state.checkbox=not st.session_state.checkbox


# st.checkbox("show input field",value=st.session_state.checkbox,on_change=toggle_input)
# if st.session_state.checkbox:
#     user_input=st.text_input("enter something")
#     st.session_state.user_input=user_input
# else:
#     user_input = st.session_state.get("user_input","")

# st.write(f"user input:{user_input}")


import streamlit as st

# Initialize session state variables
if "checkbox" not in st.session_state:
    st.session_state.checkbox = False

if "user_input" not in st.session_state:
    st.session_state.user_input = ""

def toggle_input():
    # Clear the input when checkbox is unchecked
    if not st.session_state.checkbox:
        st.session_state.user_input = ""

st.checkbox(
    "Show input field",
    key="checkbox",
    on_change=toggle_input
)

if st.session_state.checkbox:
    user_input = st.text_input(
        "Enter something",
        key="user_input"
    )
else:
    user_input = ""

st.write(f"User input: {user_input}")