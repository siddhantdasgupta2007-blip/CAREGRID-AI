from dotenv import load_dotenv
import os

load_dotenv()

# -------------------------
# TRY GEMINI IMPORT
# -------------------------
try:

    import google.generativeai as genai

    GEMINI_AVAILABLE = True

except Exception:

    GEMINI_AVAILABLE = False

# -------------------------
# CONFIGURE GEMINI
# -------------------------
if GEMINI_AVAILABLE:

    api_key = os.getenv("GEMINI_API_KEY")

    genai.configure(
        api_key=api_key
    )

    model = genai.GenerativeModel(
        "gemini-1.5-flash"
    )

# -------------------------
# LOCAL FALLBACK AI
# -------------------------
def local_ai_reasoning(patient):

    symptoms = [
        s.lower().strip()
        for s in patient["symptoms"]
    ]

    analysis = []

    if "chest pain" in symptoms:

        analysis.append(
            "HIGH RISK: Possible cardiovascular involvement detected."
        )

        analysis.append(
            "Potential concerns include myocardial ischemia."
        )

        analysis.append(
            "Recommended diagnostics: ECG, Troponin."
        )

        analysis.append(
            "Immediate cardiology consultation advised."
        )

    elif "fever" in symptoms:

        analysis.append(
            "MEDIUM RISK: Infectious condition suspected."
        )

        analysis.append(
            "Recommended diagnostics: CBC, Platelet Count."
        )

    else:

        analysis.append(
            "LOW RISK: No critical indicators detected."
        )

    return "\n\n".join(analysis)

# -------------------------
# MAIN AI FUNCTION
# -------------------------
def generate_ai_analysis(patient):

    # GEMINI AVAILABLE
    if GEMINI_AVAILABLE:

        try:

            prompt = f"""
            Analyze this patient clinically.

            Age: {patient['age']}
            Symptoms: {patient['symptoms']}
            Conditions: {patient['conditions']}

            Provide:
            - Risk Level
            - Concerns
            - Tests
            - Care Plan
            """

            response = model.generate_content(
                prompt
            )

            return response.text

        except Exception:

            return local_ai_reasoning(patient)

    # FALLBACK
    return local_ai_reasoning(patient)