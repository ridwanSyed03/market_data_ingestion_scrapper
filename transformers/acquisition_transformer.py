from datetime import datetime, timezone
from utils.helpers import to_mongo_date, clean_none

def transform_acquisition(api):
    return clean_none({
        "acquisitionId": api.get("id"),
        "acquirerCompanyId": api.get("companyId"),
        "domainName": api.get("domainName"),
        "currency": api.get("currency"),
        "synopsis": api.get("synopsis"),

        "acquisitionType": api.get("acquisitionType", "").lower().replace(" acquisition", ""),
        "stakesAcquired": api.get("stakesAcquired"),
        "prominenceFactor": api.get("prominenceFactor"),

        "announcementDate": to_mongo_date(api.get("announcementDate")),
        "boardApprovalDate": to_mongo_date(api.get("boardApprovalDate")),
        "completionDate": to_mongo_date(api.get("completionDate")),

        "valuation": api.get("valuation"),
        "sharePrice": api.get("sharePrice"),

        "totalAmountPaid": api.get("totalAmountPaid"),
        "amountPaidInStock": api.get("amountPaidInStock"),
        "amountPaidInCash": api.get("amountPaidInCash"),

        "acquirers": [
            {
                "companyId": a.get("id"),
                "type": a.get("type"),
                "stakesAcquired": a.get("stakesAcquired"),
                "totalAmountPaid": a.get("totalAmountPaid"),
                "amountPaidInStock": a.get("amountPaidInStock"),
                "amountPaidInCash": a.get("amountPaidInCash"),
                "facilitators": [
                    {
                        "id": str(f.get("id")),
                        "idx": int(f.get("idx")),
                        "notablePeople": f.get("notablePeople"),
                        "type": f.get("type"),
                        "isPrimary": bool(f.get("isPrimary")),
                    }
                    for f in a.get("facilitators", [])
                ]
            }
            for a in api.get("acquirers", [])
        ],

        "sellers": [
            {
                "companyId": s.get("id"),
                "type": s.get("type"),
                "facilitators": [
                    {
                        "id": str(f.get("id")),
                        "idx": int(f.get("idx")),
                        "notablePeople": f.get("notablePeople"),
                        "type": f.get("type"),
                        "isPrimary": bool(f.get("isPrimary")),
                    }
                    for f in s.get("facilitators", [])
                ]
            }
            for s in api.get("sellers", [])
        ],

        "createdAt": datetime.now(timezone.utc)
    })