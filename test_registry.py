"""
Test JARVIS Tool Registry.
"""

from ai.registry import ToolRegistry


def test_function():
    return "Tool works!"


registry = ToolRegistry()

registry.register(
    name="test_tool",
    description="A test tool",
    function=test_function
)

tool = registry.get("test_tool")

print("Tool name:", tool.name)
print("Description:", tool.description)
print("Result:", tool.function())