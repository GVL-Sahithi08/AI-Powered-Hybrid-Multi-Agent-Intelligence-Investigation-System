# IntelliScope – AI-Powered Hybrid Multi-Agent Intelligence Investigation System

IntelliScope is an AI-powered research and intelligence investigation platform designed to automate complex research workflows through coordinated specialized AI agents.

It combines web-based research and user-uploaded PDF documents to collect, analyze, assess and organize information into structured research reports.

Built using Python, Agno, Google Gemini, Tavily and Streamlit, IntelliScope functions as an AI-powered research team where specialized agents handle different stages of an investigation.

## Project Overview

Traditional research often requires manually searching multiple sources, reading lengthy documents, comparing evidence and preparing detailed reports.

IntelliScope aims to simplify this process through a hybrid multi-agent architecture that coordinates different research activities within a unified platform.

Users can submit a research question, provide supporting PDF documents and initiate an investigation. The system processes the information through specialized agents and generates a structured research report.

## Key Features

- **Research Coordination:** Organizes the investigation process and coordinates the execution of specialized agents.
- **Web Research:** Searches the internet using Tavily and gathers relevant information from online sources.
- **PDF Analysis:** Extracts and analyzes information from uploaded PDF documents, including page references.
- **Evidence Assessment:** Identifies duplicate sources, conflicting information, weak evidence and potentially unsupported claims.
- **Research Analysis:** Examines different perspectives, identifies patterns and evaluates opportunities, challenges and implications.
- **Automated Report Generation:** Produces structured research reports containing findings and references.
- **Streamlit Dashboard:** Provides an interactive interface to initiate investigations and access generated reports.
- **Agent Execution Monitoring:** Supports visibility into agent execution progress and status, with live monitoring enhancements under development.

## Multi-Agent Architecture

IntelliScope uses six specialized AI agents coordinated through a central workflow component.

| Component                   | Responsibility                                           |
| --------------------------- | -------------------------------------------------------- |
| Coordinator Workflow        | Plans and coordinates the research process               |
| Web Research Agent          | Searches online sources and summarizes relevant findings |
| Document Analysis Agent     | Extracts and analyzes information from uploaded PDFs     |
| Evidence Verification Agent | Assesses evidence quality, duplicates and contradictions |
| Analysis Agent              | Synthesizes findings and identifies insights             |
| Report Generation Agent     | Generates structured research reports                    |

### Research Workflow

1. **Research Initiation:** The user submits a research question through the dashboard.
2. **Research Coordination:** The coordinator workflow organizes the investigation.
3. **Information Collection:** The Web Research Agent gathers online information.
4. **Document Investigation:** The Document Analysis Agent processes uploaded PDF documents.
5. **Evidence Assessment:** The Evidence Verification Agent examines the collected information.
6. **Analytical Synthesis:** The Analysis Agent identifies patterns, compares perspectives and develops insights.
7. **Report Generation:** The Report Generation Agent organizes the findings into a detailed research report.
8. **Results Presentation:** The dashboard provides access to the investigation results.

## Technology Stack

| Technology               | Purpose                                                    |
| ------------------------ | ---------------------------------------------------------- |
| Python                   | Core application development                               |
| Agno                     | Multi-agent development and orchestration                  |
| Google Gemini            | Large Language Model integration                           |
| Tavily                   | Web search and information retrieval                       |
| Streamlit                | Interactive dashboard                                      |
| PDF Processing Libraries | PDF text extraction and document analysis                  |
| SQLite                   | Planned investigation history and persistence enhancements |

## Application Screenshots

*Screenshots will be added as the application interface and monitoring features are finalized.*

\<!-- Add screenshots here after creating the screenshots folder -->

\<!-- Example: ![IntelliScope Dashboard]\(screenshots/home.png) ![Research Results]\(screenshots/generated_report.png) -->
<img width="1895" height="909" alt="image" src="https://github.com/user-attachments/assets/513bda28-9f2d-4790-9c31-c18a0733d012" />
<img width="1885" height="912" alt="image" src="https://github.com/user-attachments/assets/e6e028df-8622-4771-b032-e717e6406b5b" />
<img width="1894" height="904" alt="image" src="https://github.com/user-attachments/assets/f4c7d234-60e9-4ba8-95e6-b725c0135d9d" />
<img width="1893" height="909" alt="image" src="https://github.com/user-attachments/assets/bdcb0e92-8b06-458b-82d3-e02e14572f50" />

## Project Structure

```text
IntelliScope/
│
├── agents/
│   ├── analysis_agent.py
│   ├── document_analysis_agent.py
│   ├── evidence_verification_agent.py
│   ├── report_generation_agent.py
│   └── web_research_agent.py
│
├── database/
├── documents/
├── models/
├── reports/
├── tests/
├── tools/
├── workflows/
│
├── .streamlit/
├── app.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*The structure above is representative; additional files and modules may be present in the repository.*
### Project Architecture
<img width="994" height="1552" alt="image" src="https://github.com/user-attachments/assets/e10c50da-8e16-4833-8951-9ae37ebbf469" />


## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd IntelliScope
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your API credentials:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholder values with your own API keys.

**Security Notice:** Never commit your actual `.env` file, API keys or other credentials to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the IntelliScope dashboard.

## Example Research Question

**Research Topic:**

"What are the opportunities, challenges and potential risks of Generative AI in the Indian education system?"

IntelliScope can investigate this topic by collecting online information, analyzing uploaded research papers, assessing supporting evidence, comparing different perspectives and generating a structured research report.

## Advantages

- Combines online research with document-based analysis.
- Divides complex research activities among specialized AI agents.
- Supports structured evidence assessment.
- Organizes information from multiple sources.
- Automates research synthesis and report generation.
- Provides a unified interface for research activities.

## Current Limitations

- AI-generated findings may contain inaccurate interpretations or hallucinations.
- Research quality depends on available web search results and uploaded documents.
- Evidence assessment does not guarantee absolute factual correctness.
- Scanned or image-based PDFs may require additional OCR support.
- Large documents and extensive research tasks may encounter processing or context limitations.
- External API availability, rate limits and usage costs can affect execution.
- Continuous real-time intelligence monitoring is not currently supported.

## Future Enhancements

- Complete live agent execution monitoring.
- Implement investigation history and SQLite integration.
- Improve report export and formatting capabilities.
- Enhance evidence evaluation and source reliability assessment.
- Improve support for large document collections.
- Extend workflow orchestration and agent performance evaluation.

## Project Status

**Ongoing Development**

The current implementation includes the core hybrid research workflow, specialized agents, web research, PDF analysis, evidence assessment, analytical synthesis, report generation and Streamlit dashboard.

Further enhancements are planned to improve monitoring, persistence and overall usability.

## Developer

**G. V. L. Sahithi**

B.Tech – Computer Science and Engineering (Data Science)



*IntelliScope is a personal AI project exploring multi-agent collaboration, hybrid information retrieval and intelligent research automation.*
