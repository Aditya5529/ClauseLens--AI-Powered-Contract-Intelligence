import asyncio
import os
from pydantic import BaseModel
from pydantic_ai import Agent
# Try importing TestModel if available, otherwise just use OpenAIModel
from pydantic_ai.models.test import TestModel

class MyModel(BaseModel):
    summary: str

# Define a test model that returns valid JSON for our schema
class ParamTestModel(TestModel):
    def agent_model(self, *args, **kwargs):
        return '{"summary": "test_success"}'

async def main():
    print("--- START DEBUG ---")
    try:
        import pydantic_ai
        print(f"pydantic-ai version: {getattr(pydantic_ai, '__version__', 'unknown')}")
        
        # 1. Instantiate Generic Agent
        print("\n1. Instantiating Agent[MyModel]...")
        # We use a TestModel to guarantee specific output without hitting real API
        # PydanticAI >= 0.0.24 often has TestModel
        try:
            model = TestModel()
        except:
            # Fallback if TestModel not found, try to import from specific location or assume mocked behavior
            print("TestModel not available directly. Using dummy.")
            model = None

        if model:
            # Configure model to return JSON that matches MyModel
            # Note: TestModel usage depends on version. 
            # If we can't easily mock, we'll use a real one but standard fallback.
            pass

        # Let's use the ACTUAL agent.py logic but patched with a dummy model
        agent = Agent[MyModel](
            'openai:gpt-4o', # name doesn't matter for custom model
            system_prompt="test",
        )
        
        # Manually inject a custom function to mock the run if we can't use TestModel
        # Or, inspecting the class might be enough.
        
        print("\n2. Inspecting Agent instance...")
        print(f"Agent dir: {dir(agent)}")
        print(f"Agent result_type: {getattr(agent, 'result_type', 'N/A')}")
        
        # 3. Running a dummy execution? 
        # Since we might not have internet or keys in this isolated test context if env vars aren't loaded,
        # we will rely on checking the source code of the result object class if we can import it.
        
        from pydantic_ai.result import RunResult
        print("\n3. Inspecting RunResult class...")
        print(f"RunResult dir: {dir(RunResult)}")
        print(f"RunResult annotations: {getattr(RunResult, '__annotations__', 'N/A')}")
        
    except Exception as e:
        print(f"CRITICAL ERROR in DEBUG: {e}")
        import traceback
        traceback.print_exc()

    print("--- END DEBUG ---")

if __name__ == "__main__":
    asyncio.run(main())
