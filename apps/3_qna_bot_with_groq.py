#LLM
#TOOL=Tavily Search Tool
#Agent
#Memory
#Straming 
#Web Interface


from dotenv import load_dotenv
load_dotenv()

import streamlit as st

from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


# LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    streaming=True
)


# TOOL
search_tool = TavilySearch()
tools = [search_tool]


# MEMORY
if "memory" not in st.session_state:
    st.session_state.memory = InMemorySaver()

if "history" not in st.session_state:
    st.session_state.history = []


# AGENT
agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt="""
    You are a helpful search agent.
    Use Tavily to search the web whenever
    current information is required.
    """
)


# WEB INTERFACE
st.subheader("QnA Bot with Groq and Tavily Search Tool")


# Display previous messages
for message in st.session_state.history:
    st.chat_message(message["role"]).markdown(message["content"])


query = st.chat_input("Ask a question:")

if query:

    st.chat_message("user").markdown(query)

    st.session_state.history.append(
        {"role": "user", "content": query}
    )

  
    response = agent.stream(
        {"messages": [{"role": "user", "content": query}]},
        config={
            "configurable": {
                "thread_id": "id6"
            }
        },
        stream_mode="messages"
    )

    ai_container = st.chat_message("assistant")

    with ai_container:
        spacer = st.empty()
        answer = ""

        for chunk, metadata in response:

            if chunk.content:
                if isinstance(chunk.content, str):
                    answer += chunk.content
                    spacer.markdown(answer + "▌")

        spacer.markdown(answer)

    st.session_state.history.append(
        {"role": "assistant", "content": answer}
    )
