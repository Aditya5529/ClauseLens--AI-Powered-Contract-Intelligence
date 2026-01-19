from pydantic_ai import Agent
import inspect

print("Agent init signature:", inspect.signature(Agent.__init__))
