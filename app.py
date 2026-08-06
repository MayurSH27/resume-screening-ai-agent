from parser import extract_text_from_pdf
from scorer import score_resume

resume_path = "resumes/mayur_resume.pdf"

with open(
    "job_description/software_engineer.txt",
    "r",
    encoding="utf-8"
) as file:
    job_description = file.read()

resume = extract_text_from_pdf(resume_path)

response = score_resume(
    resume,
    job_description
)

print(response)
