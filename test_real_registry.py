from ai.registry import ToolRegistry


registry = ToolRegistry()

print("Number of tools:", len(registry.all_tools()))

print("\nAvailable tools:")

for name, tool in registry.all_tools().items():

    print(
        f"- {tool.name}: "
        f"{tool.description}"
    )