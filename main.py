import streamlit as st

st.title("Simple Streamlit App!")
st.header("Welcome")
st.write("This is a basic streamlit app.")

# Text input
name = st.text_input("Enter your name:")

if name:
    st.success(f"Hello, {name}! \nHow are you?")

# Slider
number = st.slider("Pick your age", 0, 100)
st.write(f"Your age is {number}")
# Button
if st.button("Submit"):
    st.write("Form submitted!") 
else:
    st.write("Please fill out the form and submit.")       
    