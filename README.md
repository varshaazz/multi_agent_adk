# Smart Resume Analyzer – Google ADK Multi-Agent System

## Overview

This project implements a multi-agent Resume Analyzer using Google ADK and Gemini (`gemini-2.5-flash`).

The system:
1. Researches required skills for a job role (using `google_search`)
2. Compares resume vs job description
3. Generates a structured report with strengths and missing skills

Architecture:
Root Agent → Research Agent → Analysis Agent → Report Agent  
(Sequential orchestration)

---

## Setup

1. Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate

```

2.Install dependencies

```bash
pip install -r requirements.txt
```

3.Create .env file

```bash
GOOGLE_API_KEY=your_api_key_here
```
EXAMPLE INPUT 
Analyze this resume for Data Scientist role.

Resume:
Python, SQL, Machine Learning, Deep Learning, 2 years experience,
worked on NLP projects.

Job Description:
Looking for TensorFlow, NLP, Deep Learning, Statistics, MLOps.

