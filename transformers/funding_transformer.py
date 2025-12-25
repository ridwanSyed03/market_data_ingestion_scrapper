from datetime import datetime, timezone
from bson.int64 import Int64
from utils.helpers import to_mongo_date, clean_none

def transform_fundings(api):
    return clean_none({
        "companyIds": [
            c.get("id")
            for c in api.get("companies", [])
        ],

        "name": api.get("name"),

        "date": to_mongo_date(api.get("date")),

        "currency": api.get("currency"),

        "amount": (
            {
                "value": api["amount"].get("value")
            }
            if api.get("amount") else None
        ),

        "amountInOtherCurrencies": {
            currency: {
                "value": values.get("value")
            }
            for currency, values in api.get("amountInOtherCurrencies", {}).items()
        },

        "investorList": [
            {
                "investorId": i.get("id"),
                "investorType": i.get("investorType") or i.get("type"),
                "isFirstInvestment": i.get("isFirstInvestment"),
                "domain": i.get("domain"),
                "isLead": i.get("isLead"),
                "idx": Int64(i.get("idx")) if i.get("idx") is not None else None
            }
            for i in api.get("investorList", [])
        ],

        "valuation": (
            {
                "baseCurrency": api["valuation"].get("baseCurrency"),

                "amount": {
                    "value": api["valuation"]["amount"].get("value"),
                    "min": api["valuation"]["amount"].get("min"),
                    "max": api["valuation"]["amount"].get("max")
                },

                "normalizedAmount": {
                    "value": api["valuation"]["normalizedAmount"].get("value"),
                    "min": api["valuation"]["normalizedAmount"].get("min"),
                    "max": api["valuation"]["normalizedAmount"].get("max")
                },

                "amountInOtherCurrencies": {
                    currency: {
                        "value": values.get("value"),
                        "min": values.get("min"),
                        "max": values.get("max")
                    }
                    for currency, values in api["valuation"]
                    .get("amountInOtherCurrencies", {})
                    .items()
                }
            }
            if api.get("valuation") else None
        ),

        "createdAt": to_mongo_date(api.get("createdDate")) or datetime.now(timezone.utc)
    })

