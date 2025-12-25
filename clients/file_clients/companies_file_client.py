from clients.file_clients.base_file_client import BaseFileClient

class CompaniesFileClient(BaseFileClient):
    def fetch(self, company_ids=None):
        data = self.read()
        return data if isinstance(data, list) else [data]
