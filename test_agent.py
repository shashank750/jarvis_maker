from ai.agent import Agent


agent = Agent()

print("JARVIS Agent started.")

response = agent.think("Please create a file")

print("\nFinal response")
print(response)