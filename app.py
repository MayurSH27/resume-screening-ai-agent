import json

from parser import extract_text_from_pdf
from scorer import score_resume
from utils import get_resume_files, clean_json_response
from config import RESUME_FOLDER, JOB_DESCRIPTION_FILE

# Read JD

with open(
    JOB_DESCRIPTION_FILE,
    encoding="utf-8"
) as file:
    job_description = file.read()

resume_files = get_resume_files(
    RESUME_FOLDER
)

results = []

for resume in resume_files:

    print(f"\nProcessing: {resume}")

    resume_text = extract_text_from_pdf(resume)

    response = score_resume(
        resume_text,
        job_description
    )

    try:
        data = clean_json_response(response)
        results.append(data)

    except Exception:
        print("Invalid JSON received.")

print("\nFinished Processing.")

print(results)

results.sort(
    key=lambda x: x["overall_score"],
    reverse=True
)

from exporter import(
    export_csv,
    export_json
)

from config import OUTPUT_FOLDER

export_json(
    results,
    OUTPUT_FOLDER
)

export_csv(
    results,
    OUTPUT_FOLDER
)

print("\nTop Candidates\n")

for candidate in results:

    print(
        candidate["candidate_name"],
        candidate["overall_score"]
    )

