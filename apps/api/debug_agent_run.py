from pydantic_ai import Agent
import inspect

# Instantiate minimal agent
try:
    agent = Agent('test')
    print("Agent run signature:", inspect.signature(agent.run))
except Exception as e:
    print("Error init agent:", e)

# Also check if we can pass result_type to run
