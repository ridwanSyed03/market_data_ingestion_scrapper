from datetime import datetime, timezone
from utils.helpers import clean_none

def transform_feed(api: dict):
    return clean_none({
        "feedId": api.get("id"),
        "name": api.get("name"),
        "description": api.get("description"),
        "definition": api.get("definition"),
        "includes": api.get("includes"),
        "excludes": api.get("excludes"),
        "primaryGeo": api.get("primaryGeo"),
        "practiceAreas": api.get("practiceAreas", []),
        "createdAt": datetime.now(timezone.utc),
        "updatedAt": datetime.now(timezone.utc)
    })
