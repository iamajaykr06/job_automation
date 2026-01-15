from automation.database import init_db, save_jobs
from automation.emailer import send_email
from automation.logger import logger
from automation.fetch import fetch_job_page, parse_jobs
from automation.process import filter_jobs
from config import KEYWORDS


def main():
    try:
        init_db()

        html = fetch_job_page()
        jobs = parse_jobs(html)

        filtered = filter_jobs(jobs, KEYWORDS)

        new_jobs = save_jobs(filtered)

        logger.info(f"New jobs saved: {len(new_jobs)}")

        if new_jobs:
            send_email(new_jobs)


    except Exception:
        logger.exception("Automation failed")


if __name__ == "__main__":
    main()
