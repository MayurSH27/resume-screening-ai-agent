from parser import extract_text_from_pdf

resume_path = "resumes/mayur_resume.pdf"

resume_text = extract_text_from_pdf(resume_path)

print("=" * 80)
print("EXTRACTED RESUME")
print("=" * 80)

print(resume_text)