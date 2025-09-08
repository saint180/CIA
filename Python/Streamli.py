import streamlit as st

st.title("Basic Streamlit Widgets")
st.header("Header")
st.subheader("Subheader")
st.text("This is a simple text.")
st.markdown("**This is bold markdown text.**")

name = st.text_input("Enter your name")
if st.button("Greet"):
    st.write(f"Hello, {name}!")

number = st.number_input("Pick a number", min_value=0, max_value=100, step=1)
st.write(f"Number selected: {number}")

option = st.selectbox("Select an option", ["Option 1", "Option 2", "Option 3"])
st.write(f"Selected: {option}")

options = st.multiselect("Select multiple options", ["A", "B", "C"])
st.write(f"Multiple selected: {options}")

agree = st.checkbox("I agree")
if agree:
    st.write("Agreed!")

status = st.radio("Choose status", ["Active", "Inactive"])
st.write(f"Status: {status}")

value = st.slider("Slide a value", 0, 100)
st.write(f"Slider value: {value}")

date = st.date_input("Pick a date")
st.write(f"Date: {date}")

time = st.time_input("Pick a time")
st.write(f"Time: {time}")

uploaded_file = st.file_uploader("Upload a file")
if uploaded_file is not None:
    st.write("File uploaded:", uploaded_file.name)

st.color_picker("Pick a color")

st.text_area("Write something")

st.sidebar.title("Sidebar Widgets")
st.sidebar.button("Sidebar Button")
st.sidebar.radio("Sidebar Radio", ["Yes", "No"])
st.sidebar.selectbox("Sidebar Selectbox", ["One", "Two", "Three"])
