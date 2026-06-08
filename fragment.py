# import streamlit as st
# st.title("my awesom app")
# @st.fragment()
# def toggle_and_text():
#     cols=st.columns(2)
#     cols[0].toggle("toggle")
#     cols[1].text_area("enter text")

# @st.fragment()
# def filter_and_file():
#     new_cols=st.columns(5)
#     new_cols[0].checkbox("filter")
#     new_cols[1].file_uploader("upload image")
#     new_cols[2].selectbox("choose option",["option1","option2","option3"])
#     new_cols[3].slider("select value",0,100,50)
#     new_cols[4].text_input("enter text")


# toggle_and_text()
# cols=st.columns(2)
# cols[0].selectbox("select",[1,2,3],None)
# cols[1].button("update")
# filter_and_file()




import streamlit as st

st.set_page_config(layout="wide")

st.title("My Awesome App")

@st.fragment()
def toggle_and_text():
    col1, col2 = st.columns(2)

    with col1:
        st.toggle("Toggle")

    with col2:
        st.text_area("Enter Text")


@st.fragment()
def filter_and_file():

    st.file_uploader("Upload Image")

    col1, col2 = st.columns(2)

    with col1:
        st.checkbox("Filter")
        st.selectbox(
            "Choose Option",
            ["Option 1", "Option 2", "Option 3"]
        )

    with col2:
        st.slider("Select Value", 0, 100, 50)
        st.text_input("Enter Text")


toggle_and_text()

col1, col2 = st.columns(2)

with col1:
    st.selectbox("Select", [1, 2, 3])

with col2:
    st.button("Update")

st.divider()

filter_and_file()