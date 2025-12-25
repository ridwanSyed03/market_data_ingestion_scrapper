from clients.base_client import BaseAPIClient

class CompaniesClient(BaseAPIClient):
    """
    Fetches detailed company data
    """

    def fetch(self, company_ids: list[str]):
        payload = {
            "view": "companyData",
            "filter": {
                "id": company_ids
            }
        }
        return self.post(payload)
