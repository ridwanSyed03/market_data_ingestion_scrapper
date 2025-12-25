import os
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
MONGO_URI = os.getenv("MONGO_URI")

COMPANIES_API = os.getenv("COMPANIES_API")
FUNDING_ROUNDS_API = os.getenv("FUNDING_ROUNDS_API")
ACQUISITIONS_API = os.getenv("ACQUISITIONS_API")
FEEDS_API = os.getenv("FEEDS_API")

if not ACCESS_TOKEN:
    raise RuntimeError("ACCESS_TOKEN not set")

if not MONGO_URI:
    raise RuntimeError("MONGO_URI not set")
