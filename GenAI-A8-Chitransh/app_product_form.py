
import streamlit as st

st.title("PRODUCT FORM")
st.sidebar.header("Add Product Details")

name = st.sidebar.text_input("Enter product name")

category = st.sidebar.selectbox(
    "Select Category",
    ["Laptop", "Phone", "Accessories", "Tablet", "Other"]
)

price = st.sidebar.number_input(
    "Enter product price",
    min_value=0.0,
    step=100.0
)


if st.sidebar.button("Add Product"):

    if name.strip() == "":
        st.warning("Please enter product name")

    elif price <= 0:
        st.warning("Please enter a valid price")

    else:
        st.success("Product added successfully!")

        st.subheader("Product Details")

        st.write("Product Name:", name)
        st.write("Category:", category)
        st.write("Price: ₹", price)
