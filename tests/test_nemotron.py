from agents.nvidia_client import ask_nemotron

prompt = """
A simulated factory machine has:
Temperature: 95 degrees
Vibration: High

Explain possible maintenance concerns
and suggest safe inspection steps.
"""

try:
    result = ask_nemotron(prompt)

    print("\nNVIDIA Nemotron Response:")
    print(result)

except Exception as error:
    print("Nemotron test failed:", error)