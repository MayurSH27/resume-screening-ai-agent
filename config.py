import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if GROQ_API_KEY is None:
    raise ValueError(
        "Groq API key not found.\nCreate a .env file add:\nGROQ_API_KEY=your_key"
    )
