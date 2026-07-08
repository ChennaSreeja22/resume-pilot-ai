# 📄 ResumePilot AI: Multi-Agent Career Assistant

ResumePilot AI is a multi-agent resume analysis system built using **LangGraph**, **LangChain**, **Streamlit**, **Groq**, and **Google Gemini**.

The application allows users to upload a resume in **PDF format** and receive a comprehensive analysis through a pipeline of specialized AI agents. Each agent focuses on a specific task, such as resume review, ATS optimization, interview preparation, and final career recommendations.

---

## 🚀 Features

- 📄 Upload resumes in PDF format
- 📝 Resume quality review and feedback
- 🎯 ATS (Applicant Tracking System) optimization analysis
- 💬 Personalized interview preparation questions
- 📊 Comprehensive career report
- 🤖 Multi-agent workflow powered by LangGraph
- 🔄 Automatic fallback from Groq to Gemini if needed
- 📥 Downloadable career report
- 🖥️ Interactive Streamlit interface

---

# 🏗️ System Architecture

The project follows the **Pipeline Orchestration Pattern** using LangGraph.

```text
          Resume PDF
               │
               ▼
      Resume Review Agent
               │
               ▼
    ATS Optimization Agent
               │
               ▼
      Interview Coach Agent
               │
               ▼
      Career Report Agent
               │
               ▼
        Final Career Report
```

Each agent performs a dedicated task and passes its output to the next agent using a shared LangGraph state.

---

# 🤖 AI Agents

## 📝 Resume Review Agent

Analyzes the uploaded resume and provides:

- Resume strengths
- Resume weaknesses
- Formatting suggestions
- Skills assessment
- Overall resume rating

---

## 🎯 ATS Optimization Agent

Evaluates the resume for Applicant Tracking Systems.

Provides:

- ATS Score
- Missing keywords
- Missing technical skills
- Missing soft skills
- ATS improvement suggestions

---

## 💬 Interview Coach Agent

Generates interview preparation questions based on the resume and ATS analysis.

Includes:

- HR Questions
- Technical Questions
- Project-based Questions
- Questions based on missing skills

---

## 📊 Career Report Agent

Combines the outputs of all previous agents into a professional career report containing:

- Executive Summary
- Resume Review
- ATS Analysis
- Interview Preparation
- Final Career Recommendations

---

# ⚙️ Failure Handling

The application includes a fallback mechanism for improved reliability.

- Primary LLM: **Groq**
- Automatic Fallback: **Google Gemini**

If Groq is unavailable or rate-limited, the system automatically switches to Gemini without interrupting the user experience.

---

# 🛠️ Tech Stack

- Python
- Streamlit
- LangGraph
- LangChain
- Groq API
- Google Gemini API
- PyMuPDF (fitz)
- python-dotenv

---

# 📂 Project Structure

```text
resume-pilot-ai/
│
├── agents/
│   ├── review_agent.py
│   ├── ats_agent.py
│   ├── interview_agent.py
│   └── report_agent.py
│
├── utils/
│   ├── __init__.py
│   └── pdf_reader.py
│
├── app.py
├── config.py
├── graph.py
├── state.py
├── test_graph.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# 📸 Application Workflow

1. Upload a resume in PDF format.
2. Resume text is extracted using PyMuPDF.
3. LangGraph coordinates four specialized AI agents.
4. Each agent contributes to the shared workflow.
5. A comprehensive career report is generated.
6. Users can download the final report.

---

# 💻 Installation

## 1. Clone the repository

```bash
git clone https://github.com/ChennaSreeja22/resume-pilot-ai.git
cd resume-pilot-ai
```

---

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

---

## 5. Run the application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

# 📖 How It Works

1. The user uploads a resume in PDF format.
2. The PDF is converted into plain text.
3. LangGraph orchestrates four specialized AI agents.
4. Each agent performs a dedicated analysis.
5. Results are combined into a final career report.
6. Users can view and download the report.

---

# 🎯 Project Highlights

- Multi-Agent AI System
- LangGraph Pipeline Orchestration
- Shared State Management
- Automatic LLM Fallback
- Streamlit Interactive Interface
- Modular Agent Design
- Downloadable Reports

---

# 🚀 Future Improvements

- Support for DOCX resumes
- Resume vs Job Description matching
- ATS score visualization
- PDF report generation
- Multi-language support
- Resume version comparison
- Skill gap analysis
- Personalized learning recommendations

---

# 👨‍💻 Author

**Chenna Sreeja**

Engineering Physics

Learners' Space 2026 – Agentic AI Capstone Project

---

## ⭐ Acknowledgements

This project was developed as part of the **Learners' Space 2026 Agentic AI Capstone Project**, demonstrating the implementation of a **multi-agent AI system** using LangGraph, LangChain, and modern Large Language Models.