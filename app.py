import json
import os

from tqdm import tqdm
from colorama import Fore
from colorama import Style
from colorama import init
from logger import logger
from parser import extract_text_from_pdf
from scorer import score_resume
from ats import calculate_ats_score

from utils import (
    get_resume_files,
    clean_json_response,
    display_results,
    display_statistics
)
from config import (
    RESUME_FOLDER,
    JOB_DESCRIPTION_FILE
)


init(autoreset=True)
logger.info("Application Started")

print("=" * 70)
print(
    Fore.CYAN +
    "Resume Screening AI Agent"
)
print("=" * 70)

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

for resume in tqdm(
    resume_files,
    desc="Processing Resumes"
):
    logger.info(
        f"Processing {resume}"
    )

    print(f"\nProcessing: {os.path.basename(resume)}")

    resume_text = extract_text_from_pdf(resume)

    ats_score, matched, missing = calculate_ats_score(
        resume_text,
        job_description
    )

    response = score_resume(
        resume_text,
        job_description
    )

    try:
        data = clean_json_response(response)
        data["ats_score"] = ats_score
        data["matched_skills"] = matched
        data["missing_skills"] = missing
        results.append(data)

    except Exception:
        print("Invalid JSON received.")

print(
    Fore.GREEN +
    "\nFinished Processing Successfully!\n"
)

logger.info(
    f"Finished processing {resume}"
)

# print(results)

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

display_results(results)
display_statistics(results)

logger.info(
    "Application Finished Successfully"
)