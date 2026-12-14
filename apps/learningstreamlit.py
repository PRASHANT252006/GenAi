import streamlit as st

st.title("Learning Streamlit")
st.markdown(
    """
- python
- CPP
- Java
"""
)
st.markdown("[Visit Google](https://www.google.com)")
st.markdown("""
```python
def hello():
    print("Hello World")
    return "Hello World"
""")

st.markdown("<h1 style='color:blue;'>This is a blue heading</h1>", unsafe_allow_html=True)

st.button("Click Me")
st.text_input("Enter your name")
st.text_area("Enter your message")
st.slider("Select a value", 0, 100, 50)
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