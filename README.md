# FactoryMind AI – Smart Factory Multi-Agent System

A lightweight, laptop-friendly multi-agent AI prototype that simulates smart factory operations, detects abnormal machine conditions, predicts equipment risks, and generates maintenance recommendations.

## Live Application

Try FactoryMind AI here:

https://factory-mind-ai.streamlit.app/

## Project Demonstration Reports

FactoryMind AI has been tested using two simulated machine operating scenarios.

### 1. Normal Machine Operation

- Machine ID: M-01
- Risk Level: LOW
- Risk Score: 0/100
- Approval Status: NOT_REQUIRED

📄 [View Normal Scenario Report](docs/FactoryMind-Normal-Scenario.pdf)

### 2. Abnormal Machine Operation

- Machine ID: M-02
- Risk Level: HIGH
- Risk Score: 73/100
- Detected Issues: High temperature and high vibration
- Approval Status: PENDING

📄 [View Abnormal Scenario Report](docs/FactoryMind-Abnormal-Scenario.pdf)

## System Architecture

![FactoryMind AI System Architecture](docs/FactoryMind-System-Architecture.png)

## Agent Workflow

![FactoryMind AI Agent Workflow](docs/FactoryMind-Agent-Workflow.png)

## Project Overview

FactoryMind AI demonstrates how multiple specialized AI agents can collaborate to monitor simulated factory operations and support maintenance decisions.

## Implemented Features

- Synthetic machine sensor simulator
- **Monitoring Agent:** Detects abnormal sensor conditions using threshold-based rules.
- **Predictive Intelligence Agent:** Calculates explainable equipment risk scores using a rule-based approach.
- **Decision-Making Agent:** Recommends corrective actions based on predefined safety rules and risk levels.
- **Execution & Orchestration Agent:** Coordinates the agents and records recommendations for human review.
- NVIDIA Nemotron API integration for AI-generated analysis.
- SQLite event history.
- Streamlit dashboard for monitoring, risk analysis, and recommendations.

## Technology Stack

- **Language:** Python
- **AI Integration:** NVIDIA Nemotron API
- **Frontend / Dashboard:** Streamlit
- **Database:** SQLite
- **Data Processing:** Pandas
- **Visualization:** Plotly
- **API Client:** OpenAI-compatible NVIDIA API client

## System Requirements

- Windows 10/11
- Python 3.10 or newer
- 8 GB RAM recommended
- No NVIDIA GPU required for this API-based prototype
- Internet connection required for NVIDIA API calls

## Project Structure

```text
FactoryMind-AI/
├── agents/
│   ├── monitoring_agent.py
│   ├── predictive_agent.py
│   ├── decision_agent.py
│   ├── orchestration_agent.py
│   └── nvidia_client.py
├── dashboard/
│   └── app.py
├── database/
│   └── db.py
├── simulator/
│   └── factory_simulator.py
├── tests/
├── data/
├── docs/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup (Windows PowerShell)

**1. Clone the repository**

```powershell
git clone https://github.com/Prathamesh-0639/24-Media-Assessment_4_AI_Agent_Development_For_Factoary.git
cd 24-Media-Assessment_4_AI_Agent_Development_For_Factoary
```

**2. Create and activate a virtual environment**

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**4. Configure NVIDIA API key**

Create a `.env` file in the project root:

```env
NVIDIA_API_KEY=your_nvidia_api_key_here
```

Replace the placeholder with your NVIDIA API key. Never upload your actual `.env` file to GitHub.

**5. Run the application**

```powershell
streamlit run dashboard\app.py
```

Open the local URL displayed in the terminal.

If PowerShell blocks virtual environment activation, use:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run dashboard\app.py
```

## NVIDIA Integration Status

| NVIDIA Technology | Status |
|---|---|
| NVIDIA Nemotron API | Implemented |
| NVIDIA NIM | Planned |
| NVIDIA NeMo | Planned |
| NVIDIA Embedding Models | Experimental / separate test |
| NVIDIA Omniverse | Planned |
| OpenUSD | Planned |
| NVIDIA Isaac Sim | Planned |

*Only mark a technology as implemented when it is actually integrated and working in the submitted project.*

## Safety and Limitations

- This project uses simulated factory sensor data.
- It does not connect to or control real industrial machinery.
- Predictive risk scoring currently uses transparent, rule-based heuristics; it is not a trained predictive maintenance model.
- Critical recommendations require human review and approval.
- NVIDIA-generated analysis is advisory and does not replace engineering or safety decisions.

## Future Enhancements

- Retrieval-Augmented Generation (RAG) for maintenance knowledge.
- NVIDIA NeMo-based agent orchestration.
- NVIDIA NIM deployment.
- Omniverse digital-twin visualization.
- OpenUSD-based factory scene representation.
- Advanced predictive maintenance models.

## Project Purpose

This prototype demonstrates multi-agent collaboration, AI-assisted decision support, explainable risk analysis, and human-in-the-loop orchestration for a simulated smart factory environment.
