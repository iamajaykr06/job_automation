import csv
import os

def filter_jobs(jobs, keywords):
    filtered = []

    for job in jobs:
        text = f"{job['title']} {job['company']} {job['location']}".lower()

        if any(keyword in text for keyword in keywords):
            filtered.append(job)

    return filtered


def load_existing_links(file_path):
    if not os.path.exists(file_path):
        return set()

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return {row["link"] for row in reader}
