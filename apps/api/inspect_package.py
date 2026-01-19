import pydantic_ai
print("Version:", getattr(pydantic_ai, '__version__', 'unknown'))
print("Dir:", dir(pydantic_ai))
try:
    from pydantic_ai.result import RunResult
    print("RunResult Dir:", dir(RunResult))
except ImportError:
    print("No pydantic_ai.result.RunResult")
