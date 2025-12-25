import requests
from config.endpoints import FINANCIAL_TIME_SERIES_ENDPOINTS

class FinancialsClient:
    """
    Fetches financial time-series data (paginated)
    """

    def __init__(self, access_token: str):
        self.headers = {
            "Content-Type": "application/json",
            "accessToken": access_token
        }

    def fetch_timeseries(self, url: str, company_ids: list[str]):
        offset = 0
        size = 1000
        all_results = []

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
                headers=self.headers,
                json=payload
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("result") or data.get("data") or []

            if not results:
                break

            all_results.extend(results)
            offset += size

        return all_results

    def fetch_all(self, company_ids: list[str]):
        return {
            key: self.fetch_timeseries(url, company_ids)
            for key, url in FINANCIAL_TIME_SERIES_ENDPOINTS.items()
        }
