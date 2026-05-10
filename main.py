from agents.healthcare_agents import (
    RiskAgent,
    DiagnosticAgent,
    CoordinatorAgent
)

# Synthetic patient
patient = {
    "age": 58,
    "symptoms": [
        "chest pain",
        "fatigue"
    ],
    "conditions": [
        "diabetes"
    ]
}

# Initialize agents
risk_agent = RiskAgent()
diagnostic_agent = DiagnosticAgent()
coordinator_agent = CoordinatorAgent()

# A2A Flow
risk_result = risk_agent.analyze(patient)

diagnostic_result = diagnostic_agent.analyze(patient)

coordination_result = coordinator_agent.coordinate(
    risk_result["risk"]
)

# Final Output
print("\n===== CAREGRID AI =====\n")

print("Risk Analysis:")
print(risk_result)

print("\nSuggested Tests:")
print(diagnostic_result)

print("\nCoordinator Decision:")
print(coordination_result)