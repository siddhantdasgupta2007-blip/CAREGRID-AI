from fastapi import FastAPI
from pydantic import BaseModel
from backend.ai_engine import generate_ai_analysis

app = FastAPI()

# -----------------------------------
# PATIENT MODEL
# -----------------------------------
class Patient(BaseModel):
    age: int
    symptoms: list
    conditions: list

# -----------------------------------
# ROOT ENDPOINT
# -----------------------------------
@app.get("/")
def home():

    return {
        "message": "CAREGRID AI MCP Server Running"
    }

# -----------------------------------
# RISK ANALYSIS TOOL
# -----------------------------------
@app.post("/risk_score")
def risk_score(patient: Patient):

    symptoms = [
        s.lower().strip()
        for s in patient.symptoms
    ]

    conditions = [
        c.lower().strip()
        for c in patient.conditions
    ]

    # HIGH RISK CONDITIONS
    if "chest pain" in symptoms:

        return {
            "risk": "HIGH",
            "reason": "Possible cardiovascular involvement detected"
        }

    if (
        "shortness of breath" in symptoms
        and patient.age > 60
    ):

        return {
            "risk": "HIGH",
            "reason": "Respiratory distress risk detected"
        }

    # MEDIUM RISK
    if (
        patient.age > 50
        or "diabetes" in conditions
        or "hypertension" in conditions
    ):

        return {
            "risk": "MEDIUM",
            "reason": "Age or chronic condition related risk"
        }

    # LOW RISK
    return {
        "risk": "LOW",
        "reason": "No major critical indicators detected"
    }

# -----------------------------------
# TEST RECOMMENDATION TOOL
# -----------------------------------
@app.post("/suggest_tests")
def suggest_tests(patient: Patient):

    symptoms = [
        s.lower().strip()
        for s in patient.symptoms
    ]

    tests = []

    # CARDIAC
    if "chest pain" in symptoms:

        tests.extend([
            "ECG",
            "Troponin",
            "Blood Pressure Monitoring"
        ])

    # FEVER
    if "fever" in symptoms:

        tests.extend([
            "CBC",
            "Platelet Count",
            "Temperature Monitoring"
        ])

    # RESPIRATORY
    if "shortness of breath" in symptoms:

        tests.extend([
            "Chest X-Ray",
            "Oxygen Saturation",
            "Pulmonary Function Test"
        ])

    # FALLBACK
    if len(tests) == 0:

        tests.append(
            "General Blood Test"
        )

    return {
        "tests": tests
    }

# -----------------------------------
# CARE PLAN TOOL
# -----------------------------------
@app.post("/care_plan")
def care_plan(patient: Patient):

    symptoms = [
        s.lower().strip()
        for s in patient.symptoms
    ]

    actions = []

    # CARDIAC
    if "chest pain" in symptoms:

        actions.extend([
            "Immediate cardiology consultation",
            "Continuous vitals monitoring",
            "Emergency evaluation if symptoms worsen"
        ])

    # FEVER
    elif "fever" in symptoms:

        actions.extend([
            "Hydration recommended",
            "Monitor temperature regularly",
            "Follow-up within 48 hours"
        ])

    # GENERAL
    else:

        actions.extend([
            "Routine physician consultation",
            "Monitor symptoms",
            "General clinical evaluation"
        ])

    return {
        "actions": actions
    }

# -----------------------------------
# FHIR PATIENT RESOURCE
# -----------------------------------
@app.post("/generate_fhir")
def generate_fhir(patient: Patient):

    return {
        "resourceType": "Patient",
        "active": True,
        "age": patient.age,
        "symptoms": patient.symptoms,
        "conditions": patient.conditions
    }

# -----------------------------------
# AI CLINICAL REASONING TOOL
# -----------------------------------
@app.post("/ai_analysis")
def ai_analysis(patient: Patient):

    result = generate_ai_analysis(
        patient.dict()
    )

    return {
        "analysis": result
    }


@app.get("/")
def home():
    return {
        "message": "CAREGRID AI Backend Running"
    }


@app.api_route("/mcp", methods=["GET", "POST"])
def mcp():
    return {
        "name": "CAREGRID AI MCP Server",
        "version": "1.0",
        "description": "Healthcare multi-agent MCP server",
        "tools": [
            {
                "name": "risk_score",
                "endpoint": "/risk_score",
                "method": "POST"
            },
            {
                "name": "suggest_tests",
                "endpoint": "/suggest_tests",
                "method": "POST"
            },
            {
                "name": "care_plan",
                "endpoint": "/care_plan",
                "method": "POST"
            },
            {
                "name": "generate_fhir",
                "endpoint": "/generate_fhir",
                "method": "POST"
            },
            {
                "name": "ai_analysis",
                "endpoint": "/ai_analysis",
                "method": "POST"
            }
        ]
    }