import streamlit as st

username = st.text_input("Enter username")
password = st.text_input("Enter password", type="password")

if st.button("Register"):
    if username and password:
        st.success("Registration completed!")
    else:
        st.error("Please fill all fields.")