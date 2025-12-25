from clients.base_client import BaseAPIClient

class FundingsClient(BaseAPIClient):
    """
    Fetches funding rounds for companies
    """

    def fetch(self, company_ids: list[str]):
        payload = {
            "filter": {
                "companyId": company_ids
            }
        }
        return self.post(payload)
