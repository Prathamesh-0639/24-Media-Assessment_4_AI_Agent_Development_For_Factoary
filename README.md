# FactoryMind AI – Smart Factory Multi-Agent System

A lightweight, laptop-friendly multi-agent AI prototype that simulates smart factory operations, detects abnormal machine conditions, evaluates equipment risks, and generates maintenance recommendations.

## 🚀 Live Application

**Try FactoryMind AI:**

https://factory-mind-ai.streamlit.app/

**GitHub Repository:**

https://github.com/Prathamesh-0639/24-Media-Assessment_4_AI_Agent_Development_For_Factoary

## 📸 Project Demonstration Reports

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

## 🏗️ System Architecture

The architecture illustrates the system components, agent responsibilities, NVIDIA Nemotron integration, database persistence, and human review process.

![FactoryMind AI System Architecture](docs/FactoryMind-System-Architecture.png)

## 🔄 Agent Workflow

The workflow illustrates the sequential execution of specialized agents, risk assessment, advisory AI analysis, recommendation generation, and result storage.

![FactoryMind AI Agent Workflow](docs/FactoryMind-Agent-Workflow.png)

## 📌 Project Overview

FactoryMind AI demonstrates how multiple specialized AI agents can collaborate to monitor simulated factory operations and support maintenance decisions.

The system coordinates different agents to identify abnormal conditions, evaluate equipment risks, and generate recommendations using predefined safety rules and NVIDIA Nemotron analysis.

## ✨ Implemented Features

- Synthetic machine sensor simulator.
- **Monitoring Agent:** Detects abnormal sensor conditions using threshold-based rules.
- **Predictive Intelligence Agent:** Calculates explainable equipment risk scores using rule-based heuristics.
- **Decision-Making Agent:** Recommends corrective actions based on predefined safety rules and risk levels.
- **Execution & Orchestration Agent:** Coordinates agent execution and records workflow results.
- **NVIDIA Nemotron API Integration:** Generates AI-assisted equipment analysis and maintenance recommendations.
- **SQLite Event History:** Stores simulated machine events and workflow results.
- **Streamlit Dashboard:** Displays machine conditions, risk scores, AI analysis, and recommendations.
- **Risk Visualization:** Displays equipment risk information through interactive charts.

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| AI Integration | NVIDIA Nemotron API |
| Dashboard | Streamlit |
| Database | SQLite |
| Data Processing | Pandas |
| Visualization | Plotly |
| API Client | OpenAI-compatible NVIDIA API client |
| Version Control | Git and GitHub |

## 💻 System Requirements

- Windows 10/11
- Python 3.10 or newer
- 8 GB RAM recommended
- No NVIDIA GPU required for this API-based prototype
- Internet connection required for NVIDIA API calls

## 📂 Project Structure

```text
FactoryMind-AI/
│
├── agents/
│   ├── __init__.py
│   ├── monitoring_agent.py
│   ├── predictive_agent.py
│   ├── decision_agent.py
│   ├── orchestration_agent.py
│   └── nvidia_client.py
│
├── dashboard/
│   └── app.py
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── simulator/
│   ├── __init__.py
│   └── factory_simulator.py
│
├── tests/
│   ├── test_decision_agent.py
│   ├── test_embeddings.py
│   ├── test_nemotron.py
│   └── test_nvidia.py
│
├── docs/
│   ├── FactoryMind-System-Architecture.png
│   ├── FactoryMind-Agent-Workflow.png
│   ├── FactoryMind-Normal-Scenario.pdf
│   └── FactoryMind-Abnormal-Scenario.pdf
│
├── data/
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup (Windows PowerShell)

### 1. Clone the Repository

```powershell
git clone https://github.com/Prathamesh-0639/24-Media-Assessment_4_AI_Agent_Development_For_Factoary.git

cd 24-Media-Assessment_4_AI_Agent_Development_For_Factoary
```

### 2. Create and Activate a Virtual Environment

```powershell
py -3.11 -m venv .venv

.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure NVIDIA API Key

Create a `.env` file in the project root directory.

Add your NVIDIA API key:

```env
NVIDIA_API_KEY=your_nvidia_api_key_here
```

Replace the placeholder with your actual NVIDIA API key.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 5. Run the Application

```powershell
streamlit run dashboard\app.py
```

Open the local URL displayed in your terminal to access the dashboard.

If PowerShell blocks virtual environment activation, use:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt

.venv\Scripts\python.exe -m streamlit run dashboard\app.py
```

## 🌐 Deployment – Streamlit Community Cloud

FactoryMind AI is deployed using Streamlit Community Cloud.

**Live Application:**

https://factory-mind-ai.streamlit.app/

The NVIDIA API key is configured through Streamlit Cloud Secrets and should not be stored in the public GitHub repository.

## 🧠 NVIDIA Integration Status

| NVIDIA Technology | Status |
|---|---|
| NVIDIA Nemotron API | Implemented |
| NVIDIA NIM | Planned |
| NVIDIA NeMo | Planned |
| NVIDIA Embedding Models | Experimentally tested separately |
| NVIDIA Omniverse | Planned |
| OpenUSD | Planned |
| NVIDIA Isaac Sim | Planned |

The current prototype integrates NVIDIA Nemotron through an OpenAI-compatible API client.

Other NVIDIA technologies are documented as potential future integrations and are not claimed as implemented.

## 🔐 Safety and Limitations

- The project uses simulated factory sensor data only.
- It does not connect to or control real industrial machinery.
- Predictive risk scoring uses transparent, rule-based heuristics; it is not a trained predictive maintenance model.
- High-risk recommendations are marked as PENDING for manual review.
- A complete interactive supervisor approval/rejection workflow is not implemented in this prototype.
- NVIDIA-generated analysis is advisory and does not replace engineering or industrial safety decisions.

## 🔮 Future Enhancements

- Retrieval-Augmented Generation (RAG) for maintenance knowledge.
- NVIDIA NeMo-based agent orchestration.
- NVIDIA NIM deployment.
- Omniverse digital-twin visualization.
- OpenUSD-based factory scene representation.
- Advanced predictive maintenance models.
- Persistent database integration.
- Improved agent evaluation and monitoring.

## 🎯 Project Purpose

This prototype demonstrates multi-agent collaboration, AI-assisted decision support, explainable risk analysis, and human-in-the-loop recommendation workflows for a simulated smart factory environment.

It explores how agentic AI and NVIDIA technologies can support intelligent industrial monitoring and predictive maintenance applications.

## 👨‍💻 Developer

**Prathamesh Powar**

B.Tech – Computer Science and Engineering

**Project:** FactoryMind AI – Smart Factory Multi-Agent System

**GitHub:** https://github.com/Prathamesh-0639

**Live Demo:** https://factory-mind-ai.streamlit.app/

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application.
