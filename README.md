# 🤖 Resume Screening AI Agent

An AI-powered Resume Screening Agent built using **Python** and the **Groq API**. The application extracts text from PDF resumes, compares them against a job description using a Large Language Model (LLM), ranks candidates, and exports the results in both CSV and JSON formats.

## ✨ Features

- 📄 Extracts text from PDF resumes
- 🤖 AI-powered resume evaluation using Groq LLM
- 📁 Batch processing of multiple resumes
- 📊 Candidate ranking
- 📤 CSV export
- 📤 JSON export
- 📈 Processing statistics
- 🎨 Clean terminal output

## 🛠️ Technologies Used

- Python
- Groq API
- PyMuPDF
- Pandas
- Tabulate
- Colorama
- tqdm

## 📂 Project Structure

```text
resume_screening_agent/
│── app.py
│── parser.py
│── scorer.py
│── exporter.py
│── config.py
│── prompts.py
│── utils.py
│── requirements.txt
│── resumes/
│── job_description/
│── output/
```

## 🚀 Installation

```bash
pip install -r requirements.txt
```

## ▶️ Run

```bash
python app.py
```

## 📋 Output

- Ranked candidate list
- JSON report
- CSV report
- Processing statistics
