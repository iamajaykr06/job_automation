import time
import requests
from bs4 import BeautifulSoup
from config import JOB_URL, HEADERS, MAX_RETRIES, INITIAL_DELAY


def fetch_job_page():
    delay = INITIAL_DELAY

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(
                JOB_URL,
                headers=HEADERS,
                timeout=10
            )
            response.raise_for_status()
            return response.text

        except requests.RequestException:
            if attempt == MAX_RETRIES:
                raise

            time.sleep(delay)
            delay *= 2


def parse_jobs(html):
    soup = BeautifulSoup(html, "html.parser")
    jobs = []

    job_listings = soup.select("ol.list-recent-jobs li")

    for job in job_listings:
        title_tag = job.select_one("h2 a")
        company_tag = job.select_one(".listing-company-name span")
        location_tag = job.select_one(".listing-location")

        if not title_tag:
            continue

        jobs.append({
            "title": title_tag.text.strip(),
            "company": company_tag.text.strip() if company_tag else "Unknown",
            "location": location_tag.text.strip() if location_tag else "Unknown",
            "link": f"https://www.python.org{title_tag['href']}"
        })

    return jobs
