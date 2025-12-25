import requests
from datetime import datetime, timezone
from config.endpoints import FINANCIAL_TIME_SERIES_ENDPOINTS


class FinancialBuilder:
    """
    Core financial aggregation engine.
    Groups data by (companyId, legalEntityId, year)
    """

    def __init__(self, access_token: str):
        self.headers = {
            "accessToken": access_token,
            "Content-Type": "application/json"
        }

    # ------------------------------
    # FETCH FROM API (PAGINATED)
    # ------------------------------
    def fetch_timeseries(self, url, company_ids):
        all_results = []
        offset = 0
        size = 1000

        while True:
            payload = {
                "from": offset,
                "size": size,
                "filter": {
                    "companyId": company_ids
                }
            }

            response = requests.post(
                url,
                json=payload,
                headers=self.headers
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("result") or data.get("data") or []

            if not results:
                break

            all_results.extend(results)
            offset += size

        return all_results

    # ------------------------------
    # TRANSFORM + AGGREGATE
    # ------------------------------
    def transform_timeseries(self, results, attribute_key, financial_map):
        for item in results:
            legal_entity_id = item.get("legalEntityId")
            if not legal_entity_id:
                continue

            date = item.get("timestamp", {}).get("date", {})
            year = date.get("year")
            if not year:
                continue

            year = str(year)

            values = {
                currency: obj.get("value")
                for currency, obj in
                item.get("data", {}).get("amount", {}).items()
            }

            fiscal_date = datetime(
                date.get("year"),
                date.get("month", 1),
                date.get("day", 1),
                tzinfo=timezone.utc
            )

            company_ids = item.get("companyIds") or [item.get("companyId")]

            for company_id in company_ids:
                if not company_id:
                    continue

                key = (company_id, legal_entity_id)

                if key not in financial_map:
                    now = datetime.now(timezone.utc)
                    financial_map[key] = {
                        "companyId": [company_id],
                        "legalEntityId": legal_entity_id,
                        "data": {},
                        "createdAt": now,
                        "updatedAt": now
                    }

                doc = financial_map[key]

                if year not in doc["data"]:
                    doc["data"][year] = {}

                doc["data"][year][attribute_key] = values
                doc["data"][year]["fiscalDate"] = fiscal_date
                doc["updatedAt"] = datetime.now(timezone.utc)

    # ------------------------------
    # PUBLIC API
    # ------------------------------
    def build(self, company_ids):
        financial_map = {}

        for attribute, url in FINANCIAL_TIME_SERIES_ENDPOINTS.items():
            results = self.fetch_timeseries(url, company_ids)
            self.transform_timeseries(
                results,
                attribute,
                financial_map
            )
        return list(financial_map.values())
