
import streamlit as st

st.title("Learning Streamlit")

# Markdown list
st.markdown(
    """
    - Python
    - CPP
    - Java
    """
)

# Hyperlink
st.markdown("[Visit Google](https://www.google.com)")

# Display Python code
st.markdown("""
```python
def hello():
    print("Hello World")
    return "Hello World"
```
""")

# HTML heading
st.markdown(
    "<h1 style='color:blue;'>This is a blue heading</h1>",
    unsafe_allow_html=True
)

# Button
if st.button("Click Me", key="click_btn"):
    st.write("Button clicked!")

# Text input
st.text_input("Enter your name", key="name_input")

# Text area
st.text_area("Enter your message", key="message_input")

# Slider
st.slider("Select a value", 0, 100, 50, key="slider_input")

# Tabs
tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])

with tab1:
    st.header("Python")
    st.write("Welcome to Python")

with tab2:
    st.header("C++")
    st.write("Welcome to C++")

with tab3:
    st.header("Java")
    st.write("Welcome to Java")

# Session State initialization
if "name1" not in st.session_state:
    st.session_state.name1 = ""

# Display stored name
st.write(f"Session state name: {st.session_state.name1}")

# Another text input with a unique key
name2 = st.text_input("Enter your name", key="name_input2")

# Submit button
if st.button("Submit", key="submit_btn"):
    st.session_state.name1 = name2
    st.success(f"Name saved: {st.session_state.name1}")
