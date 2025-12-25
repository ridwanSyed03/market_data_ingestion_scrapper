from clients.base_client import BaseAPIClient

class AcquisitionsClient(BaseAPIClient):
    """
    Fetches acquisition data for companies
    """

    def fetch(self, company_ids: list[str]):
        payload = {
            "filter": {
                "companyId": company_ids
            }
        }
        return self.post(payload)
