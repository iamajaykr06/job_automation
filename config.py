JOB_URL = "https://www.python.org/jobs/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
KEYWORDS = ["python", "django", "backend", "remote"]

DATA_FILE = "data/processed/jobs.csv"
DB_PATH = "data/processed/jobs.db"
MAX_RETRIES = 3
INITIAL_DELAY = 2  # seconds
