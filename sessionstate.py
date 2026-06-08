import streamlit as st 
# counter=0
# st.write(f"counter value:{counter}")
# if st.button("increment counter"):
#     counter+=1
#     st.write(f"counter increment to {counter}")
# else:
#     st.write(f"counter stays at {counter}")







st.divider()

#session state is something that we can use to store values within the same user session 

# if "counter" not in st.session_state:
#         st.session_state.counter=0
# if st.button("increment counter"):
#         st.session_state.counter+=1
#         st.write(f"counter increment to{st.session_state.counter}")
# if st.button("reset"):
#         st.session_state.counter=0
# else:
#      st.write(f"counter did not reset")
#      st.write(f"counter value:{st.session_state.counter}")



if "counter" not in st.session_state:
        st.session_state.counter=0
st.write(f"counter value:{st.session_state.counter}")
if st.button("increment counter"):
        st.session_state.counter+=1
        st.write(f"counter increment to{st.session_state.counter}")
if st.button("reset"):
        st.session_state.counter=0
else:
     st.write(f"counter did not reset")
     