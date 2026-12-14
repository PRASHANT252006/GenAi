from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

st.title("QnA Bot")
st.markdown("This is a simple QnA bot using Google Gemini 3.5 model.m")
if 'messages' not in st.session_state:
            st.session_state.messages=[]

for msg in st.session_state.messages: 
    role=msg["role"]
    content=msg["content"]
    st.chat_message(role).markdown(content)

query = st.text_input("Enter your query here:")
if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    res=llm.invoke(query)
    st.chat_message("ai").markdown(res.content[0]['text'])
    st.session_state.messages.append({"role":"ai","content":res.content[0]['text']})