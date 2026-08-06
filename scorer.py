from groq import Groq
from config import (
    GROQ_API_KEY,
    MODEL_NAME,
    TEMPERATURE
)
from prompts import SYSTEM_PROMPT

client = Groq(api_key=GROQ_API_KEY)

def score_resume(resume_text, job_description):

    user_prompt = f"""
Job Description

{job_description}

---------------------------------

Resume

{resume_text}
""" 

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content
