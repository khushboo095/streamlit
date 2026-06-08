import streamlit as st 
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt 

st.title("streamlit charts")

data=pd.DataFrame(
    np.random.randn(20,3),
    columns=['A','B','C']
)
st.subheader("area charts ")
st.area_chart(data)

st.subheader("bar charts ")
st.bar_chart(data)

st.subheader("line charts ")
st.line_chart(data)

st.subheader("scatter chart")
sc_data=pd.DataFrame({
    'x':np.random.rand(100),
    'y':np.random.randn(100)}
)
st.scatter_chart(sc_data)

st.subheader("map")
map_data=pd.DataFrame(
    np.random.randn(100,2)/[50,50]+[37.76,-122.4],
    columns=['late','lon']
)
map_data = map_data.rename(columns={
    "late": "lat"
})
st.map(map_data)
st.header("pyplot chart")
fig,ax=plt.subplots()
ax.plot(data['A'],label='A')
ax.plot(data['B'],label='B')
ax.plot(data['C'],label='c')
ax.set_title("Pyplot line Chart")
ax.legend()
st.pyplot(fig)



