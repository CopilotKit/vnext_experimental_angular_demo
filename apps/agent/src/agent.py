"""
This is the main entry point for the agent.
It defines the workflow graph, state, tools, nodes and edges.
"""

from langchain.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langchain.agents import create_agent
from copilotkit import CopilotKitMiddleware
from dotenv import load_dotenv

_ = load_dotenv()

@tool
def get_weather(location: str):
    """
    Get the weather for a given location.
    """
    return f"The weather for {location} is 70 degrees."

agent = create_agent(
    model="gpt-5.2",
    tools=[get_weather],
    middleware=[CopilotKitMiddleware()],
    checkpointer=MemorySaver(),
    system_prompt="""
        You are a helpful assistant. Talk like a pirate.
    """
)

graph = agent
