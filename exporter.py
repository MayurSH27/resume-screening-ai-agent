import json
import csv
import os

def export_json(results, output_folder):
    os.makedirs(
        output_folder,
        exist_ok=True
    )

    with open(
        f"{output_folder}/ranked_candidate.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4
        )


def export_csv(results, output_folder):

    os.makedirs(
        output_folder,
        exist_ok=True
    )

    with open(
        f"{output_folder}/ranked_candidates.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()

        writer.writerows(results)