from pydantic_ai.result import RunResult
import inspect

print("Inspect RunResult members:")
for name, val in inspect.getmembers(RunResult):
    print(name)

print("\nAnnotations:")
if hasattr(RunResult, '__annotations__'):
    for k, v in RunResult.__annotations__.items():
        print(f"{k}: {v}")
