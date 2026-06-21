import streamlit as st
import time



st.title("Hello, Streamlit!")
st.write("Welcome to your first Streamlit app.")
st.button("Click me!")
st.checkbox("Check me out!")
st.text_input("Enter some text:")
st.slider("Select a value:", 0, 100, 50)
st.selectbox("Choose an option:", ["Option 1", "Option 2", "Option 3"]) 
st.radio("Pick one:", ["Choice A", "Choice B", "Choice C"])

st.date_input("Select a date:") 
st.time_input("Select a time:")
st.file_uploader("Upload a file:")
st.color_picker("Pick a color:")
st.progress(0.5)
st.metric("Temperature", "72 °F", "+3 °F")
st.balloons()
st.snow()
st.toast("This is a toast notification!", icon="🎉")
st.success("This is a success message!")
st.error("This is an error message!")
st.warning("This is a warning message!")
st.info("This is an informational message!")
st.exception("This is an exception message!")
st.help(st.button)
st.code("print('Hello, Streamlit!')", language="python")                  
st.sidebar.title("Sidebar Title")
st.sidebar.button("Sidebar Button")
st.sidebar.selectbox("Sidebar Selectbox:", ["A", "B", "C"])
st.sidebar.slider("Sidebar Slider:", 0, 10, 5)




'Starting a long computation...'

# Add a placeholder
latest_iteration = st.empty()
bar = st.progress(0)

for i in range(100):
  # Update the progress bar with each iteration.
  latest_iteration.text(f'Iteration {i+1}')
  bar.progress(i + 1)
  time.sleep(0.1)

'...and now we\'re done!'