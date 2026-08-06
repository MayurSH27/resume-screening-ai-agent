import os
import json
from tabulate import tabulate

def get_resume_files(folder_path):
    """
    Returns all PDF files inside the given folder.
    """

    pdf_files = []

    for file in os.listdir(folder_path):
        if file.lower().endswith(".pdf"):
            pdf_files.append(
                os.path.join(folder_path, file)
            )

    return pdf_files


def clean_json_response(response):
    """
    Removes Markdown formatting from an LLM response.
    """

    response = response.strip()

    if response.startswith("```json"):
        response = response.replace("```json", "", 1)

    if response.startswith("```"):
        response = response.replace("```", "", 1)

    if response.endswith("```"):
        response = response[:-3]

    return json.loads(response.strip())

def display_results(results):
    """
    Display ranked candidates in a formatted table.
    """

    table = []

    for rank, candidate in enumerate(results, start=1):

        table.append([
            rank,
            candidate["candidate_name"],
            candidate["overall_score"],
            candidate["ats_score"],
            candidate["recommendation"]
        ])

    print("\n")

    print(tabulate(
        table,
        headers=[
            "Rank",
            "Candidate",
            "AI Score",
            "ATS %"
            "Recommendation"
        ],
        tablefmt="grid"
    ))
