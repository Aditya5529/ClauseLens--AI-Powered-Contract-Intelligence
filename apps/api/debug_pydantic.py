from pydantic_ai.models.openai import OpenAIModel
import inspect

try:
    print("Signature:", inspect.signature(OpenAIModel.__init__))
except Exception as e:
    print("Error getting signature:", e)

# Also print dir to see available fields
print("Dir:", dir(OpenAIModel))
