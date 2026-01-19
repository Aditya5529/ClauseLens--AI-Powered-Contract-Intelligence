import pydantic_ai
print("Dir pydantic_ai:", dir(pydantic_ai))

# Try to find AgentRunResult
try:
    from pydantic_ai import AgentRunResult
    print("Found AgentRunResult at top level")
    print(dir(AgentRunResult))
except ImportError:
    print("AgentRunResult not at top level")

# Try to find where it is via Agent return type?
from pydantic_ai import Agent
print("Agent run return annotation:", Agent.run.__annotations__['return'])
