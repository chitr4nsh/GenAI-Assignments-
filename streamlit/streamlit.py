import streamlit as st 

st.write("hello world")
st.title("new project")
st.write("im just a begineer")
st.header("welcome to this project000")
st.subheader("subheader ")
st.text("this is a normal project can eb use dfor anything")

## button,ui,cgexkboxes

if st.button("click me !"):
    st.write("yoi pressed me")

agree= st.checkbox("yeahhh",)
if agree :
    st.write("wow")

level = st.slider("select a level ",1,10,5)
if level == 1 :
    st.write("you choosed level 1")
elif level ==10:
    st.write("omfo")
else :
    st.write("ew")

st.text(f"selected level { level}")
file= st.file_uploader("upload your file ",type=["csv","txt","mp4"])

if file is not None:
    lines = file.read()
    st.write(lines)
else:
    st.info("Please upload a CSV file.")


