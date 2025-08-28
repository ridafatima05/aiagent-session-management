from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

assistant = Agent(
    name="Assistant",
    instructions="You are a helpful Assistant",
    model=GEMINI_MODEL
)