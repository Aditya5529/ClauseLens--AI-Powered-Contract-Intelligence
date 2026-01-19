from pydantic_ai import Agent
import inspect
import pkg_resources

try:
    ver = pkg_resources.get_distribution("pydantic-ai").version
    print(f"Version: {ver}")
except:
    print("Version not found via pkg_resources")

try:
    print("Agent init annotations:", Agent.__init__.__annotations__)
except:
    pass

print("Agent dir:", dir(Agent))
