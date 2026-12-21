from agents.nvidia_client import ask_nemotron

prompt = """
Machine ID: M-01

Temperature: 93 degrees Celsius
Vibration: 9.7 mm/s
Pressure: 10.4 bar

Risk score: 72/100
Risk level: HIGH

Analyse these readings and provide:
1. Possible equipment issue
2. Maintenance recommendation
3. Urgency level
4. Safety precautions
"""

result = ask_nemotron(prompt)

print("\nNVIDIA NEMOTRON RESPONSE:\n")
print(result)