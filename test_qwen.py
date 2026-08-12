import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "system",
            "content": """
You are a normal conversational assistant.

IMPORTANT:
Never use computer tools.
Never output TOOL.
Always answer the user normally.
"""
        },
        {
            "role": "user",
            "content": "My name is Shashank"
        }
    ]
)

print("\nQWEN RESPONSE:")
print(response["message"]["content"])