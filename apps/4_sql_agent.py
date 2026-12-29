from dotenv import load_dotenv
load_dotenv()

###db,llm,tools,create_agents,system_prompt

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri("sqlite:///tasks.db")
print("Database loaded successfully.")

db.run("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT CHECK(status IN ('pending', 'in_progress', 'completed')) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

#llm,tools,memeory,system_prompt
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    streaming=True
)
toolkit=SQLDatabaseToolkit(db=db, llm=llm)
tools=toolkit.get_tools()
for tool in tools:
    print(f"Tool name: {tool.name}\n")