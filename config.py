import os
from dotenv import load_dotenv

load_dotenv()

# ==========================
# API Configuration
# ==========================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if GROQ_API_KEY is None:
    raise ValueError(
        "Groq API key not found.\n"
        "Create a .env file add:\n"
        "GROQ_API_KEY=your_key"
    )

# ==========================
# Model Configuration
# ==========================

MODEL_NAME = "llama-3.3-70b-versatile"

TEMPERATURE = 0

# ==========================
# Project Paths
# ==========================

RESUME_FOLDER = "resumes"

JOB_DESCRIPTION_FILE = (
    "job_description/software_engineer.txt"
)

OUTPUT_FOLDER = "output"

LOG_FOLDER = "logs"