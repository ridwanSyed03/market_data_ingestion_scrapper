from clients.base_client import BaseAPIClient

class CompaniesSearchClient(BaseAPIClient):
    """
    Fetches company IDs with pagination & filters
    """

    def fetch_company_ids(self, start: int = 0, size: int = 50):
        payload = {
            "from": start,
            "size": size,
            "sort": {
                "field": "foundedYear",
                "order": "desc"
            },
            "filter": {
                "country": ["India", "United States"],
                "companyStage": [
                    "Unfunded",
                    "Seed",
                    "Early-Stage Funded",
                    "Late-Stage Funded",
                    "Acquired"
                ]
            }
        }

        data = self.post(payload)

        if isinstance(data, dict):
            data = [data]

        return [c["id"] for c in data if c.get("id")]
