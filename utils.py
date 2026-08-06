import os
import json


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