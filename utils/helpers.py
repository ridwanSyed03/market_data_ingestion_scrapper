from datetime import datetime, timezone

def to_mongo_date(d):
    """
    Converts Tracxn-style date dict to timezone-aware datetime
    """
    if not d or not all(k in d for k in ("year", "month", "day")):
        return None

    return datetime(
        d["year"],
        d["month"],
        d["day"],
        d.get("hours", 0),
        d.get("minutes", 0),
        d.get("seconds", 0),
        tzinfo=timezone.utc
    )

def clean_none(obj):
    """
    Recursively remove None values from dicts & lists
    """
    if isinstance(obj, dict):
        return {k: clean_none(v) for k, v in obj.items() if v is not None}
    if isinstance(obj, list):
        return [clean_none(i) for i in obj if i is not None]
    return obj
