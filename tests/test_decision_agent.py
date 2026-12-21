from agents.decision_agent import DecisionMakingAgent

# Simulated Monitoring Agent output
monitoring = {
    "machine_id": "M-01",
    "issues": [
        "High temperature detected",
        "Abnormal vibration detected"
    ]
}

# Simulated Predictive Agent output
prediction = {
    "machine_id": "M-01",
    "risk_level": "HIGH",
    "risk_score": 85
}

# Initialize Decision Agent
agent = DecisionMakingAgent()

# Generate decision
result = agent.decide(
    monitoring=monitoring,
    prediction=prediction
)

print("\n========== FACTORYMIND AI ==========")
print("Machine ID:", result["machine_id"])
print("Recommended Action:", result["recommended_action"])
print("Human Approval Required:",
      result["human_approval_required"])

print("\nDecision Basis:")
print(result["decision_basis"])

print("\nNVIDIA Nemotron Analysis:")
print(result["nvidia_analysis"])