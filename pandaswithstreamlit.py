import streamlit as st
import pandas as pd
st.title("streamlit elements demo")
st.subheader("dataframe")
df = pd.DataFrame(
    {
        'Name': ['Alice', 'B', 'C', 'D', 'E'],
        'Age': [22, 33, 4, 34, 9]
    }
)
st.dataframe(df)

st.divider()
#Data  editor section (editanle dataframe)

st.subheader("Data Editor")
editable_df=st.data_editor(df)


#Static table section 
st.subheader("static table ")
st.table(df)


st.divider()
st.subheader("metrics")
st.metric(label="total rows",value=len(df))


#json and dict section
sample_dict ={
    "name":"A",
    "age":23
    }
st.json(sample_dict)
st.write("dictionary view:",sample_dict)