from pydantic_ai import RunResult
print("Imported RunResult successfully")
print(dir(RunResult))
if hasattr(RunResult, '__annotations__'):
    print(RunResult.__annotations__)
