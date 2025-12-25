from clients.file_clients.base_file_client import BaseFileClient

class CompaniesSearchFileClient(BaseFileClient):
    def fetch_company_ids(self):
        data = self.read()
        return [c["id"] for c in data if c.get("id")]
