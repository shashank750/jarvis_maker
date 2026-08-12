from voice.listener import VoiceListener
from ai.agent import Agent

listener = VoiceListener()
agent = Agent()


print("================================")
print("JARVIS VOICE TEST")
print("================================")

command = listener.listen()

if command:

    print("Sending Command to Agent..")

    result = agent.think(command)

    print("\nJarvis:")
    print(result)

else:
    print("\nNo command Recognized.")
