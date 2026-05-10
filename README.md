# 🏥 CAREGRID AI

CAREGRID AI is an interoperable multi-agent healthcare coordination platform powered by MCP, A2A, and FHIR standards.

## 🚀 Features

- Multi-Agent Healthcare Workflow
- AI Clinical Reasoning
- MCP-Compatible Tool Layer
- FHIR Structured Resources
- Emergency Escalation System
- Interactive Healthcare Dashboard
- PDF Clinical Report Export
- Real-Time Patient Timeline

## 🧠 Tech Stack

- Python
- FastAPI
- Streamlit
- Google Gemini AI
- MCP
- FHIR
- A2A Agent Architecture

## ⚙️ Architecture

Patient Input  
↓  
Risk Agent  
↓  
Diagnostic Agent  
↓  
Care Coordinator Agent  
↓  
AI Clinical Reasoning  
↓  
FHIR Resource Generation  

## 🚀 Run Locally

### Install Dependencies

``'bash
pip install -r requirements.txt

Start Backend
uvicorn backend.mcp_server:app --reload

Start Frontend
streamlit run frontend/app.py

## 🛡️ Disclaimer

This project uses synthetic healthcare data and is intended for educational and hackathon purposes only.