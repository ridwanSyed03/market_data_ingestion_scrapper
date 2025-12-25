from datetime import datetime, timezone
from utils.helpers import clean_none, to_mongo_date

def transform_finacial(api):
    return clean_none({

        "companyId": api.get("companyId"),
        "legalEntityId": api.get("legalEntityId"),

        "data": {
            year: clean_none({
                "revenue": year_data.get("revenue"),
                "netProfit": year_data.get("netProfit"),
                "ebitda": year_data.get("ebitda"),
                "equity": year_data.get("equity"),
                "liabilities": year_data.get("liabilities"),
                "assets": year_data.get("assets"),
                "cashFromOperatingActivities": year_data.get("cashFromOperatingActivities"),
                "cashFromInvestingActivities": year_data.get("cashFromInvestingActivities"),
                "netCashFromFinancingActivities": year_data.get("netCashFromFinancingActivities"),
                "valuation": year_data.get("valuation"),
                "fiscalDate": to_mongo_date(year_data.get("fiscalDate"))
            })
            for year, year_data in api.get("data", {}).items()
        },

        "createdAt": datetime.now(timezone.utc),
        "updatedAt": datetime.now(timezone.utc)
    })
