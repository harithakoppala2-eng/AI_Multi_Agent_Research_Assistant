# 🤖 AI Multi-Agent Research Assistant

An intelligent AI-powered research assistant that automates web research, information analysis, claim verification, and structured report generation using a multi-agent architecture.

Built using Python, LangGraph, Streamlit, Ollama, and Llama 3.2.

## 🚀 Project Overview

The AI Multi-Agent Research Assistant helps users research a topic by coordinating four specialized AI agents.

The system collects information from online sources, analyzes key findings, assesses claims against retrieved evidence, and generates a structured research report.

The application runs Llama 3.2 locally through Ollama without requiring paid LLM APIs.

## ✨ Key Features

- Four specialized AI agents
- Automated web research
- Multiple search provider support
- DuckDuckGo and Bing search fallback
- Intelligent research analysis
- Source-based claim verification
- Unsupported claim identification
- Structured research report generation
- Downloadable Markdown reports
- Interactive Streamlit dashboard
- Local LLM inference
- No paid LLM API required
- LangGraph workflow orchestration

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Multi-agent workflow orchestration |
| LangChain Ollama | LLM integration |
| Ollama | Local model execution |
| Llama 3.2 | Large language model |
| Streamlit | Interactive user interface |
| DuckDuckGo | Web research |
| Bing | Alternative search provider |
| Markdown | Research report format |
| Git and GitHub | Version control |

## 🧠 Multi-Agent Architecture

### 1. Research Agent

- Accepts the research topic.
- Searches for relevant online information.
- Collects research sources.
- Uses an alternative search provider when necessary.
- Passes collected information to the Analysis Agent.

### 2. Analysis Agent

- Analyzes collected research information.
- Identifies important findings.
- Extracts applications and benefits.
- Identifies challenges and limitations.
- Generates a structured research analysis.

### 3. Verification Agent

- Assesses claims against retrieved sources.
- Identifies unsupported or partially supported claims.
- Highlights missing or incorrect references.
- Identifies evidence limitations.
- Recommends corrections.

### 4. Report Agent

- Combines research, analysis, and verification results.
- Generates a structured research report.
- Includes key findings and recommendations.
- Supports downloadable Markdown reports.

## 🔄 Agent Workflow

```mermaid
flowchart TD
    A[User Research Topic] --> B[Research Agent]
    B --> C[Analysis Agent]
    C --> D[Verification Agent]
    D --> E[Report Agent]
    E --> F[Final Research Report]
    F --> G[Download Markdown Report]
```

## 📂 Project Structure

```text
AI_Multi_Agent_Research_Assistant/
│
├── app.py
├── research_agent.py
├── analysis_agent.py
├── verification_agent.py
├── report_agent.py
├── workflow.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── 01_homepage.png
    ├── 02_homepage.png
    ├── 03_research_sources.png
    ├── 04_research_analysis.png
    ├── 05_verification.png
    ├── 06_final_report.png
    ├── 07_final_report.png
    ├── 08_report_download.jpeg
    └── 09_downloaded_report.png
```

## ⚙️ Installation and Setup

### Prerequisites

- Python
- Ollama
- Git
- Internet connection for web research

### Step 1: Open the Project Directory

Open the downloaded or cloned project folder in VS Code.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Download the Llama 3.2 Model

Install Ollama from:

https://ollama.com

Run:

```bash
ollama pull llama3.2
```

Ensure Ollama is running before starting the application.

### Step 6: Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 💻 Command-Line Execution

The research workflow can also be executed directly from the terminal.

```bash
python workflow.py
```

Enter a research topic when prompted.

## 📖 How to Use

1. Launch the Streamlit application.
2. Enter a research topic.
3. Click Start Research.
4. Wait for the four AI agents to complete their tasks.
5. Review the collected research sources.
6. Explore the research analysis.
7. Review the verification assessment.
8. Open the final research report.
9. Download the generated report.

## 📸 Application Screenshots

### 1. Application Homepage

![Homepage](screenshots/01_homepage.png)

### 2. Research Interface

![Research Interface](screenshots/02_homepage.png)

### 3. Collected Research Sources

![Research Sources](screenshots/03_research_sources.png)

### 4. Research Analysis

![Research Analysis](screenshots/04_research_analysis.png)

### 5. Verification Assessment

![Verification](screenshots/05_verification.png)

### 6. Generated Research Report

![Final Report](screenshots/06_final_report.png)

### 7. Final Report Continued

![Final Report Continued](screenshots/07_final_report.png)

### 8. Report Download

![Report Download](screenshots/08_report_download.jpeg)

### 9. Downloaded Markdown Report

![Downloaded Report](screenshots/09_downloaded_report.png)

## 🧪 Example Research Topic

**AI in Healthcare**

The application demonstrated:

- Collection of five research sources
- Identification of healthcare AI applications
- Analysis of potential benefits
- Identification of challenges and limitations
- Assessment of unsupported claims
- Generation of a structured research report
- Successful Markdown report download

## 🛡️ Error Handling

The application includes search provider fallback functionality.

If the primary search provider fails to retrieve results, the system attempts another provider.

The application also displays an error message when valid research sources cannot be collected.

## ⚠️ Limitations

- Web research requires an internet connection.
- Search results depend on external provider availability.
- Local model performance depends on available hardware.
- AI-generated information may contain inaccuracies.
- Automated verification does not guarantee factual accuracy.
- Research findings should be independently reviewed.

## 🌍 Use Cases

- Academic research
- Literature exploration
- Technology research
- Healthcare research
- Business research
- Educational assistance
- Automated report preparation

## 📈 Future Enhancements

- PDF report export
- Research history management
- Advanced citation validation
- Research source credibility scoring
- Document upload and analysis
- Multiple LLM support
- Parallel agent execution
- Cloud deployment
- Advanced evaluation metrics

## 🎯 Skills Demonstrated

- Generative AI
- Agentic AI
- Multi-agent systems
- Large language model integration
- LangGraph orchestration
- Prompt engineering
- Automated web research
- Source-based verification
- Python application development
- Streamlit development
- Error handling
- Dependency management
- Git and GitHub

## 📝 Disclaimer

This project is designed for educational and research assistance purposes. AI-generated reports should not replace professional advice or independent source verification.

---

⭐ Built using Python, LangGraph, Streamlit, Ollama, and Llama 3.2.
