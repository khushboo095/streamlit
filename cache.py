import streamlit as st
import time
@st.cache_data(ttl=60)
def fetch_data():
    time.sleep(3)
    return{"data":"this is cached data!"}

st.write("fetchinng data")
data=fetch_data()
st.write(data)





file_path="example.txt"
@st.cache_resource
def get_file_handler():
    file=open(file_path,"a+")
    return file


# file_handler=get_file_handler()

# if st.button("write to file"):
#     file_handler.write("New line of text\n")
#     file_handler.flush()
#     st.success("wrote a new line to the file!")

# if st.button("read file"):
#     file_handler.seek(0)
#     content=file_handler.read()
#     st.text(content)
# st.button("close file",on_click=file_handler.close)

   


# import streamlit as st

# file_path = "example.txt"

# @st.cache_resource
# def get_file_handler():
#     return open(file_path, "a+")

# file_handler = get_file_handler()

# if st.button("Write to file"):
#     if file_handler.closed:
#         st.error("File is closed. Please restart the app.")
#     else:
#         file_handler.write("New line of text\n")
#         file_handler.flush()
#         st.success("Wrote a new line to the file!")

# if st.button("Read file"):
#     if file_handler.closed:
#         st.error("File is closed. Please restart the app.")
#     else:
#         file_handler.seek(0)
#         st.text(file_handler.read())

# if st.button("Close file"):
#     file_handler.close()
#     st.warning("File closed.")






import streamlit as st

file_path = "example.txt"

@st.cache_resource
def get_file_handler():
    return open(file_path, "a+")

file_handler = get_file_handler()

# Reopen if closed
if file_handler.closed:
    st.cache_resource.clear()
    file_handler = get_file_handler()

if st.button("Write to file"):
    file_handler.write("New line of text\n")
    file_handler.flush()
    st.success("Wrote a new line!")

if st.button("Read file"):
    file_handler.seek(0)
    st.text(file_handler.read())

if st.button("Close file"):
    file_handler.close()
    st.warning("File closed.")