import streamlit as st
import requests
from datetime import datetime
from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="CAREGRID AI",
    page_icon="🏥",
    layout="wide"
)

# -----------------------------------
# PDF GENERATOR
# -----------------------------------
def generate_pdf_report(
    patient,
    risk,
    tests,
    care,
    ai
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    story = []

    # TITLE
    story.append(
        Paragraph(
            "<b>CAREGRID AI — Clinical Report</b>",
            styles['Title']
        )
    )

    story.append(Spacer(1, 20))

    # TIMESTAMP
    story.append(
        Paragraph(
            f"Generated: {datetime.now()}",
            styles['BodyText']
        )
    )

    story.append(Spacer(1, 20))

    # PATIENT SUMMARY
    story.append(
        Paragraph(
            "<b>Patient Summary</b>",
            styles['Heading2']
        )
    )

    story.append(
        Paragraph(
            f"Age: {patient['age']}",
            styles['BodyText']
        )
    )

    story.append(
        Paragraph(
            f"Symptoms: {', '.join(patient['symptoms'])}",
            styles['BodyText']
        )
    )

    story.append(
        Paragraph(
            f"Conditions: {', '.join(patient['conditions'])}",
            styles['BodyText']
        )
    )

    story.append(Spacer(1, 20))

    # RISK
    story.append(
        Paragraph(
            "<b>Risk Assessment</b>",
            styles['Heading2']
        )
    )

    story.append(
        Paragraph(
            f"Risk Level: {risk['risk']}",
            styles['BodyText']
        )
    )

    story.append(
        Paragraph(
            f"Reason: {risk['reason']}",
            styles['BodyText']
        )
    )

    story.append(Spacer(1, 20))

    # TESTS
    story.append(
        Paragraph(
            "<b>Suggested Diagnostic Tests</b>",
            styles['Heading2']
        )
    )

    for test in tests['tests']:

        story.append(
            Paragraph(
                f"• {test}",
                styles['BodyText']
            )
        )

    story.append(Spacer(1, 20))

    # CARE PLAN
    story.append(
        Paragraph(
            "<b>Immediate Care Plan</b>",
            styles['Heading2']
        )
    )

    for action in care['actions']:

        story.append(
            Paragraph(
                f"• {action}",
                styles['BodyText']
            )
        )

    story.append(Spacer(1, 20))

    # AI ANALYSIS
    story.append(
        Paragraph(
            "<b>AI Clinical Reasoning</b>",
            styles['Heading2']
        )
    )

    story.append(
        Paragraph(
            ai['analysis'].replace('\n', '<br/>'),
            styles['BodyText']
        )
    )

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf

# -----------------------------------
# CUSTOM CSS
# -----------------------------------
st.markdown("""
<style>

html, body, [class*="css"] {
    background-color: #050816;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

.main {
    background-color: #050816;
}

.hero {
    padding: 20px;
    border-radius: 20px;
    background: linear-gradient(135deg, #111827, #0F172A);
    border: 1px solid #1E293B;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 52px;
    font-weight: 800;
    color: white;
}

.hero-sub {
    color: #94A3B8;
    font-size: 18px;
}

.card {
    background: linear-gradient(135deg, #111827, #0F172A);
    padding: 24px;
    border-radius: 20px;
    border: 1px solid #1E293B;
    margin-top: 20px;
    box-shadow: 0px 0px 20px rgba(0,0,0,0.25);
}

.metric-high {
    color: #EF4444;
    font-size: 44px;
    font-weight: 800;
}

.metric-medium {
    color: #F59E0B;
    font-size: 44px;
    font-weight: 800;
}

.metric-low {
    color: #10B981;
    font-size: 44px;
    font-weight: 800;
}

.workflow-box {
    background: linear-gradient(135deg, #1E3A8A, #172554);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    font-weight: 700;
    margin-bottom: 12px;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% {
        transform: scale(1);
    }
    50% {
        transform: scale(1.02);
    }
    100% {
        transform: scale(1);
    }
}

.alert-box {
    background-color: #7F1D1D;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #EF4444;
    color: white;
    margin-top: 20px;
}

.kpi-card {
    background: linear-gradient(135deg, #111827, #1E293B);
    padding: 18px;
    border-radius: 18px;
    text-align: center;
    border: 1px solid #334155;
}

.kpi-number {
    font-size: 32px;
    font-weight: bold;
    color: #60A5FA;
}

.timeline-item {
    padding: 10px;
    border-left: 3px solid #3B82F6;
    margin-bottom: 10px;
    background-color: #0F172A;
    border-radius: 10px;
}

.stButton>button {
    width: 100%;
    height: 55px;
    border-radius: 14px;
    background: linear-gradient(135deg, #2563EB, #1D4ED8);
    color: white;
    border: none;
    font-size: 18px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# HERO SECTION
# -----------------------------------
st.markdown("""
<div class='hero'>
<div class='hero-title'>🏥 CAREGRID AI</div>
<div class='hero-sub'>
Autonomous Multi-Agent Healthcare Coordination Platform powered by MCP, A2A & FHIR
</div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# SIDEBAR
# -----------------------------------
st.sidebar.title("🧬 CAREGRID Console")

st.sidebar.markdown("---")

st.sidebar.success("System Status: ACTIVE")
st.sidebar.info("FHIR Integration: ENABLED")
st.sidebar.warning("A2A Workflow: RUNNING")

st.sidebar.markdown("---")

st.sidebar.subheader("📊 Live Metrics")

st.sidebar.metric("Active Agents", "4")
st.sidebar.metric("FHIR Resources", "12")
st.sidebar.metric("Care Plans Generated", "248")

# -----------------------------------
# KPI ROW
# -----------------------------------
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown("""
    <div class='kpi-card'>
    <div class='kpi-number'>98%</div>
    System Reliability
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown("""
    <div class='kpi-card'>
    <div class='kpi-number'>4</div>
    Active Agents
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown("""
    <div class='kpi-card'>
    <div class='kpi-number'>FHIR</div>
    Interoperability
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown("""
    <div class='kpi-card'>
    <div class='kpi-number'>LIVE</div>
    MCP Tools
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# -----------------------------------
# INPUTS
# -----------------------------------
col1, col2 = st.columns(2)

with col1:

    age = st.number_input(
        "Patient Age",
        min_value=1,
        max_value=120,
        value=55
    )

    symptoms = st.text_area(
        "Symptoms",
        placeholder="chest pain, fatigue"
    )

with col2:

    conditions = st.text_area(
        "Existing Conditions",
        placeholder="diabetes, hypertension"
    )

# -----------------------------------
# ANALYZE BUTTON
# -----------------------------------
if st.button("🚀 Analyze Patient"):

    patient = {
        "age": age,
        "symptoms": symptoms.split(","),
        "conditions": conditions.split(",")
    }

    # API CALLS
    risk = requests.post(
        "https://caregrid-ai.onrender.com/risk_score",
        json=patient
    ).json()

    tests = requests.post(
        "https://caregrid-ai.onrender.com/suggest_tests",
        json=patient
    ).json()

    care = requests.post(
        "https://caregrid-ai.onrender.com/care_plan",
        json=patient
    ).json()

    fhir = requests.post(
        "https://caregrid-ai.onrender.com/generate_fhir",
        json=patient
    ).json()

    ai = requests.post(
        "https://caregrid-ai.onrender.com/ai_analysis",
        json=patient
    ).json()

    # EMERGENCY ALERT
    if risk["risk"] == "HIGH":

        st.markdown("""
        <div class='alert-box'>
        🚨 EMERGENCY ESCALATION TRIGGERED<br><br>
        High-risk clinical condition detected.<br>
        Specialist intervention recommended immediately.
        </div>
        """, unsafe_allow_html=True)

    # MAIN GRID
    left, right = st.columns([1,1])

    # LEFT SIDE
    with left:

        # RISK CARD
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("⚠ Risk Assessment")

        if risk["risk"] == "HIGH":

            st.markdown(
                f"<p class='metric-high'>{risk['risk']}</p>",
                unsafe_allow_html=True
            )

        elif risk["risk"] == "MEDIUM":

            st.markdown(
                f"<p class='metric-medium'>{risk['risk']}</p>",
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                f"<p class='metric-low'>{risk['risk']}</p>",
                unsafe_allow_html=True
            )

        st.write(risk["reason"])

        st.markdown("</div>", unsafe_allow_html=True)

        # TESTS
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("🧪 Suggested Diagnostic Tests")

        for test in tests["tests"]:
            st.markdown(f"- {test}")

        st.markdown("</div>", unsafe_allow_html=True)

        # CARE PLAN
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("📋 Immediate Care Plan")

        for action in care["actions"]:
            st.markdown(f"- {action}")

        st.markdown("</div>", unsafe_allow_html=True)

    # RIGHT SIDE
    with right:

        # WORKFLOW
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("🤖 Agent Workflow")

        agents = [
            "Risk Agent",
            "Diagnostic Agent",
            "Care Coordinator Agent",
            "AI Clinical Reasoning Agent"
        ]

        for agent in agents:

            st.markdown(
                f"""
                <div class='workflow-box'>
                {agent}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown("⬇")

        st.markdown("</div>", unsafe_allow_html=True)

        # TIMELINE
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        st.subheader("🧬 FHIR Patient Timeline")

        current_time = datetime.now().strftime("%H:%M:%S")

        timeline = [
            "Patient Registered",
            "Symptoms Logged",
            "Risk Agent Triggered",
            "Diagnostic Tests Generated",
            "Care Plan Created",
            "FHIR Resource Generated",
            "AI Analysis Completed"
        ]

        for item in timeline:

            st.markdown(
                f"""
                <div class='timeline-item'>
                ✅ {current_time} — {item}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # AI ANALYSIS
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("🧠 AI Clinical Reasoning")

    st.write(ai["analysis"])

    st.markdown("</div>", unsafe_allow_html=True)

    # FHIR RESOURCE
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("🧬 FHIR Patient Resource")

    st.json(fhir)

    st.markdown("</div>", unsafe_allow_html=True)

    # PDF REPORT
    pdf_report = generate_pdf_report(
        patient,
        risk,
        tests,
        care,
        ai
    )

    st.download_button(
        label="📄 Download Clinical PDF Report",
        data=pdf_report,
        file_name="caregrid_clinical_report.pdf",
        mime="application/pdf"
    )