import streamlit as st 
st.sidebar.title("this is the sidebar")
st.sidebar.write("you can please element like sliders,buttons,and text here")
sidebar_input=st.sidebar.text_input("enter something in the sidebar")

tab1,tab2,tab3=st.tabs(["tab 1","tab2","tab3"])
with tab1:
    st.write("you are in tab 1")
with tab2:
    st.write("you are in the tab 2 ")
with tab3:
    st.write("you are in tab3")
col1,col2=st.columns(2)

with col1:
    st.header("column1")
    st.write("content for column 1 ")
with col2:
    st.header("column2")
    st.write("content for column 2 ")
with st.container(border=True):
    st.write("this is insde a contineer")
    st.write("this is insde a contineer")
    st.write("this is insde a contineer")
  
    

placeholder=st.empty()
placeholder.write("empty placeholder,useful for dynamic content")

if st.button("update placeholder"):
    placeholder.write("this content of this placeholder has been updated ")

with st.expander("expand for more details"):
    st.write("this is additional information that is hidden by my fault ")
    st.write("this is additional information that is hidden by my fault ")
st.write("hoover over this for a button")
st.button("button with tooltip",help="this is a tooltip or power on hover")

if sidebar_input:
    st.write(f"you entered in the sidebar:{sidebar_input}")