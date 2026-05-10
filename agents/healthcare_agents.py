import requests

BASE_URL = "http://127.0.0.1:8000"

# -------------------------
# RISK AGENT
# -------------------------
class RiskAgent:

    def analyze(self, patient):

        response = requests.post(
            f"{BASE_URL}/risk_score",
            json=patient
        )

        return response.json()

# -------------------------
# DIAGNOSTIC AGENT
# -------------------------
class DiagnosticAgent:

    def analyze(self, patient):

        response = requests.post(
            f"{BASE_URL}/suggest_tests",
            json=patient
        )

        return response.json()

# -------------------------
# COORDINATOR AGENT
# -------------------------
class CoordinatorAgent:

    def coordinate(self, risk):

        if risk == "HIGH":
            return {
                "priority": "URGENT",
                "action": "Immediate follow-up required"
            }

        return {
            "priority": "NORMAL",
            "action": "Routine monitoring"
        }

# -------------------------
# AI AGENT
# -------------------------
class AIClinicalAgent:

    def analyze(self, patient):

        response = requests.post(
            f"{BASE_URL}/ai_analysis",
            json=patient
        )

        return response.json()