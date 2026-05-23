# 📄 Smart ATS System using Generative AI

## 📸 Application UI Preview
![Smart ATS UI](images/ats_ui.png)

## 📌 Project Overview

Smart ATS System is an AI-powered Resume Analysis and ATS Evaluation platform developed using Python, Streamlit, LangChain, and Google Gemini LLM. The application is designed to help job seekers optimize their resumes according to specific job descriptions by leveraging the capabilities of Generative AI and Large Language Models (LLMs).

In today’s highly competitive job market, most companies use Applicant Tracking Systems (ATS) to filter resumes before they even reach recruiters. Many candidates get rejected not because they lack skills, but because their resumes are not optimized according to ATS requirements. This project solves that problem by intelligently comparing resumes with job descriptions and providing meaningful insights to improve compatibility.

The system allows users to upload their resume in PDF format and paste a job description. Using advanced prompt engineering and Google Gemini’s reasoning capabilities, the application evaluates the alignment between the resume and the job role. It then generates an ATS match percentage, identifies missing keywords, highlights strengths and weaknesses, and provides improvement suggestions to enhance the resume.

This project demonstrates practical implementation of:
- Generative AI
- Prompt Engineering
- LLM Integration
- PDF Processing
- Structured JSON Outputs
- Streamlit-based AI Applications
- LangChain Integration

The project is designed with modular architecture and follows better engineering practices such as environment variable management, structured prompting, exception handling, and temporary file management.

---

# 🚀 Features

## 📑 Resume Upload and Parsing
Users can upload resumes in PDF format. The application extracts textual content from the uploaded resume using `PyPDFLoader`.

## 🧠 AI-Powered Resume Analysis
The extracted resume text and the job description are analyzed using Google Gemini LLM to understand contextual alignment between candidate skills and job requirements.

## 📊 ATS Match Percentage
The application estimates how well the resume matches the provided job description by generating an ATS compatibility score.

## ❌ Missing Keyword Detection
The system identifies important technical skills, tools, and keywords that are missing from the resume.

## ✅ Strength Analysis
The application highlights strong areas in the resume that align well with the job description.

## ⚠ Weakness Detection
Weak or missing sections are identified to help users improve resume quality.

## 📈 Resume Improvement Suggestions
Actionable recommendations are generated to help users optimize their resumes.

## 🧾 Professional Profile Summary
The application creates a summarized evaluation of the candidate profile.

## 🎨 Interactive User Interface
A clean and interactive UI is built using Streamlit for better user experience.

## 🔒 Secure API Key Management
Sensitive API keys are stored securely using environment variables and `.env` files.

---

# 🛠 Technology Stack

## Programming Language
- Python

## Frontend Framework
- Streamlit

## AI & LLM Frameworks
- LangChain
- LangChain Google GenAI
- LangChain Community

## Large Language Model
- Gemini 2.5 Flash Lite

## PDF Processing
- PyPDFLoader
- pypdf

## Environment Variable Management
- python-dotenv

## Package Management
- uv Package Manager

---

# 📂 Project Structure

```bash
ATS_System/
│
├── .venv/                 # Virtual Environment
├── images/                # Images
│   └── ats_ui.png         # UI Image         
├── app.py                 # Main Streamlit Application
├── requirements.txt       # Project Dependencies
├── .env                   # Environment Variables
├── pyproject.toml         # UV Project Configuration
├── uv.lock                # Dependency Lock File
└── README.md              # Project Documentation
```

---

# ⚙️ Installation and Setup Guide

## Step 1 — Clone the Repository

Clone the GitHub repository to your local system.

```bash
git clone https://github.com/mohitrj02/ATS_System-GenAI.git
cd ATS_System
```

---

## Step 2 — Initialize Virtual Environment using UV

Create a virtual environment using the modern Python package manager `uv`.

```bash
uv venv
```

---

## Step 3 — Activate the Virtual Environment

### Windows PowerShell

```bash
.venv\Scripts\Activate.ps1
```

### Windows CMD

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

---

## Step 4 — Install Project Dependencies

Install all required libraries using the `requirements.txt` file.

```bash
uv pip install -r requirements.txt
```

---

## Step 5 — Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

You can generate your Gemini API key from:

https://makersuite.google.com/app/apikey

---

# ▶️ Running the Application

Start the Streamlit server using:

```bash
streamlit run app.py
```

Once executed, the application will automatically launch in your browser.

---

# 🧠 Working of the System

## Step 1 — Resume Upload
The user uploads a resume in PDF format through the Streamlit interface.

## Step 2 — PDF Text Extraction
The uploaded PDF is temporarily stored and processed using `PyPDFLoader` to extract textual information from all pages.

## Step 3 — Data Cleaning
The extracted text is cleaned and optimized before sending it to the LLM.

## Step 4 — Prompt Construction
A structured prompt is dynamically generated using:
- Resume content
- Job description
- AI instructions

The prompt guides the model to produce structured ATS analysis.

## Step 5 — LLM Processing
The prompt is sent to the Google Gemini 2.5 Flash Lite model through LangChain integration.

## Step 6 — AI Analysis
The model performs:
- Semantic resume analysis
- Skill comparison
- Keyword matching
- Contextual reasoning

## Step 7 — Structured JSON Response
The model returns structured JSON containing:
- ATS score
- Missing keywords
- Strengths
- Weaknesses
- Suggestions
- Summary

## Step 8 — Result Rendering
The JSON response is parsed and displayed using Streamlit UI components.

---

# 🧩 Core Generative AI Concepts Used

## Large Language Models (LLMs)
The project uses Gemini LLM for contextual understanding and intelligent reasoning.

## Prompt Engineering
Structured prompts are designed to improve output consistency and reliability.

## Structured JSON Outputs
The model is instructed to return valid JSON responses for easier parsing and UI rendering.

## System and Human Prompt Architecture
The application uses separate system and human messages to improve instruction control.

## AI Workflow Orchestration
The application demonstrates how AI pipelines are integrated into real-world systems.

---

# 🔥 Engineering Improvements Implemented

## ✅ Structured Prompt Engineering
The prompts are professionally structured to improve output consistency.

## ✅ Exception Handling
The application handles:
- API errors
- Invalid PDFs
- Parsing failures
- Missing inputs

## ✅ Temporary File Management
Temporary files are securely handled using Python’s `tempfile` module.

## ✅ Secure API Key Management
Environment variables are used to avoid exposing sensitive credentials.

## ✅ Dynamic UI Rendering
Structured AI outputs are displayed dynamically in categorized sections.

## ✅ Modular Function Design
Functions are separated for:
- PDF extraction
- AI analysis
- UI rendering

This improves maintainability and scalability.

---

# 📸 Sample Output

## ATS Match Score

```json
{
  "ATS_Match_Percentage": "85%"
}
```

---

## Missing Keywords

```json
[
  "Docker",
  "AWS",
  "TensorFlow",
  "CI/CD"
]
```

---

## Example Improvement Suggestion

```json
[
  "Add cloud deployment experience",
  "Mention machine learning frameworks",
  "Highlight impactful project metrics"
]
```

---

# 📈 Future Enhancements

The current version is a foundational ATS system. Future versions can include advanced GenAI capabilities such as:

## 🔹 Semantic Skill Matching
Using embeddings and vector similarity instead of direct keyword matching.

## 🔹 Resume Rewriting
Automatically generating optimized resume bullet points.

## 🔹 RAG Architecture
Integrating Retrieval-Augmented Generation for better contextual analysis.

## 🔹 AI Interview Preparation
Generating interview questions based on the resume and job description.

## 🔹 Multi-Agent AI Systems
Creating multiple AI agents for:
- Resume analysis
- Job matching
- Interview preparation
- Career guidance

## 🔹 Database Integration
Storing user history and analytics using databases.

## 🔹 Authentication System
Adding secure login/signup functionality.

---

# 🧪 Real-World Use Cases

This project can be used for:
- Resume optimization
- Career preparation
- Skill gap analysis
- ATS compatibility checking
- Placement assistance
- Recruitment support systems

---

# 💡 Skills Demonstrated Through This Project

This project demonstrates practical understanding of:

- Generative AI
- Large Language Models
- Prompt Engineering
- LangChain Integration
- Streamlit Development
- Python Backend Development
- PDF Processing
- JSON Parsing
- Environment Variable Management
- AI Application Architecture

---

# ⭐ Support the Project

If you found this project useful, please consider giving it a ⭐ on GitHub.
