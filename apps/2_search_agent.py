
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Initialize memory
memory = InMemorySaver()

# Initialize search tool
search_tool = TavilySearch()

# Create agent
agent = create_agent(
    model=llm,
    tools=[search_tool],
    checkpointer=memory,
    system_prompt="You are a helpful search agent. Use Tavily to search the web whenever current information is required."
)

# Thread configuration
config = {
    "configurable": {
        "thread_id": "id1"
    }
}

# Run agent
while True:
    query = input("User: ")

    if query.lower() in ["exit", "quit"]:
        print("Exiting the search agent.")
        break

    response = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        config=config
    )

    print(f"Agent: {response['messages'][-1].content}")
