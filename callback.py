# # # import streamlit as st 
# # # if"step"not in st.session_state:
# # #     st.session_state.step=1
# # # if"info"not in st.session_state:
# # #     st.session_state.info={}
# # # if st.session_state.step==1:
# # #     st.header("part1 : Info")
# # #     name=st.text_input("Name",value=st.session_state.info.get("name",""))


# # #     if st.button("Next"):
# # #         st.session_state.info["name"]=name
# # #         st.session_sate.step = 2
# # # elif st.session_state.step==2:
# # #     st.header("part 2:Review")
# # #     st.write(f"**Name**:{st.session_state.info.get('name','')}")
# # #     if st.button("submit"):
# # #         st.success("great!")
# # #         st.balloons()
# # #         st.session_state.info={}
# # #     if st.button("back"):
# # #         st.session_state.step=1

# # import streamlit as st

# # # Initialize session state
# # if "step" not in st.session_state:
# #     st.session_state.step = 1

# # if "info" not in st.session_state:
# #     st.session_state.info = {}

# # # Step 1
# # if st.session_state.step == 1:
# #     st.header("Part 1: Info")

# #     name = st.text_input(
# #         "Name",
# #         value=st.session_state.info.get("name", "")
# #     )

# #     if st.button("Next"):
# #         st.session_state.info["name"] = name
# #         st.session_state.step = 2

# # # Step 2
# # elif st.session_state.step == 2:
# #     st.header("Part 2: Review")

# #     st.write(f"**Name:** {st.session_state.info.get('name', '')}")

# #     if st.button("Submit"):
# #         st.success("Great!")
# #         st.balloons()

# #         st.session_state.info = {}
# #         st.session_state.step = 1

# #     if st.button("Back"):
# #         st.session_state.step = 1




# import streamlit as st

# # Initialize session state
# if "step" not in st.session_state:
#     st.session_state.step = 1

# if "info" not in st.session_state:
#     st.session_state.info = {}

# def go_to_step2(name):
#     st.session_state.info["name"]=name
#     st.session_state.step=2

# def go_to_step1():
#     st.session_state.step=1
    

    

# # Step 1
# if st.session_state.step == 1:
#     st.header("Part 1: Info")

#     name = st.text_input(
#         "Name",
#         value=st.session_state.info.get("name", "")
#     )

#     if st.button("Next"):
#         st.session_state.info["name"] = name
#         st.session_state.step = 2

# # Step 2
# elif st.session_state.step == 2:
#     st.header("Part 2: Review")

#     st.write(f"**Name:** {st.session_state.info.get('name', '')}")

#     if st.button("Submit"):
#         st.success("Great!")
#         st.balloons()

#         st.session_state.info = {}
#     st.button("Back",on_click=go_to_step1)


import streamlit as st

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 1

if "info" not in st.session_state:
    st.session_state.info = {}

# Callback functions
def go_to_step2(name):
    st.session_state.info["name"] = name
    st.session_state.step = 2

def go_to_step1():
    st.session_state.step = 1

# Step 1
if st.session_state.step == 1:
    st.header("Part 1: Info")

    name = st.text_input(
        "Name",
        value=st.session_state.info.get("name", "")
    )

    st.button(
        "Next",
        on_click=go_to_step2,
        args=(name,)
    )

# Step 2
elif st.session_state.step == 2:
    st.header("Part 2: Review")

    st.write(f"**Name:** {st.session_state.info.get('name', '')}")

    if st.button("Submit"):
        st.success("Great!")
        st.balloons()

        st.session_state.info = {}
        st.session_state.step = 1

    st.button(
        "Back",
        on_click=go_to_step1
    )