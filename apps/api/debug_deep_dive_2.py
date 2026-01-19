from pydantic_ai import Agent, RunResult
from pydantic import BaseModel
import asyncio

class MyModel(BaseModel):
    summary: str

async def main():
    try:
        # We can't easily run a real agent without a model that returns what we want.
        # But we can inspect the TYPE verification if we can Mock it.
        # If not, let's look at source code of RunResult if possible.
        import inspect
        from pydantic_ai import AgentRunResult
        print("AgentRunResult annotations:")
        for k, v in AgentRunResult.__annotations__.items():
            print(f"{k}: {v}")
            
    except Exception as e:
        print(e)

if __name__ == "__main__":
    asyncio.run(main())
