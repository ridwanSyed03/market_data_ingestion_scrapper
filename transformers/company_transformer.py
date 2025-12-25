from datetime import datetime, timezone
from utils.helpers import to_mongo_date, clean_none
from bson.int64 import Int64

def transform_company(api):
    doc = clean_none({
        "companyId": api.get("id"),
        "name": api.get("name"),
        "logo": api.get("logo"),

        "website": [
            {
                "url": w.get("url"),
                "isPrimary": w.get("isPrimary")
            }
            for w in api.get("website", [])
        ],

        "foundedYear": api.get("foundedYear"),
        "shortDescription": api.get("shortDescription"),
        "detailedDescription": api.get("detailedDescription"),

        "locations": [
            {
                "city": l.get("city", {}).get("name"),
                "state": l.get("state", {}).get("name"),
                "country": l.get("country", {}).get("name"),
                "continent": l.get("continent", {}).get("name"),
            }
            for l in api.get("locations", [])
        ],

        "geosServed": api.get("geosServed"),
        "stage": api.get("stage"),

        "isAcquirer": api.get("isAcquirer"),
        "hasInvestment": api.get("hasInvestment"),
        "hasFemaleFounder": api.get("hasFemaleFounder"),

        "editorRating": (
            {
                "rationale": api["editorRating"].get("rationale"),
                "rating": api["editorRating"].get("rating"),
                "lastUpdatedDate": to_mongo_date(
                    api["editorRating"].get("lastUpdatedDate")
                )
            }
            if api.get("editorRating") else None
        ),

        "keyPeople": [
            {
                "personId": p.get("id"),
                "firstName": p.get("name", {}).get("firstName"),
                "lastName": p.get("name", {}).get("lastName"),
                "designation": p.get("designation")
            }
            for p in api.get("keyPeople", [])
        ],

        "geoRelevance": api.get("geoRelevance"),
        "primaryTaxonomy": api.get("primaryTaxonomy"),
        "otherTaxonomy": api.get("otherTaxonomy"),
        "legalEntities": api.get("legalEntities"),
        "socialMedia": api.get("socialMediaProfiles"),

        "mobileApp": api.get("mobileApp"),

        "tracxnScore": api.get("tracxnScore"),
        "tracxnInvestmentScore": api.get("tracxnInvestmentScore"),
        "investmentCount": api.get("investmentCount"),
        "statusUpdatedDate": to_mongo_date(api.get("statusUpdatedDate")),
        "peopleBackgroundFlags": api.get("peopleBackgroundFlags"),

        "createdAt": datetime.now(timezone.utc),
        "updatedAt": datetime.now(timezone.utc),
    })

    # 🔥 CAST AFTER clean_none (CRITICAL)
    if "mobileApp" in doc:
        if "totalDownloads" in doc["mobileApp"]:
            doc["mobileApp"]["totalDownloads"] = Int64(
                doc["mobileApp"]["totalDownloads"]
            )
        if "totalReviews" in doc["mobileApp"]:
            doc["mobileApp"]["totalReviews"] = Int64(
                doc["mobileApp"]["totalReviews"]
            )

    return doc
