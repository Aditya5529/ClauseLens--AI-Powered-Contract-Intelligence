from pydantic_ai import Agent
from pydantic import BaseModel

class MyModel(BaseModel):
    x: int

try:
    # Try generic instantiation
    agent = Agent[MyModel]('test')
    print("Agent is generic!")
    print(f"Agent result type: {getattr(agent, 'result_type', 'Not Found')}")
except Exception as e:
    print(f"Agent is NOT generic: {e}")

try:
    # Check if result_type works via generic at runtime
    agent = Agent('test', result_type=MyModel)
    print("Agent accepts result_type in init (retry)")
except Exception as e:
    print(f"Agent rejects result_type in init: {e}")
