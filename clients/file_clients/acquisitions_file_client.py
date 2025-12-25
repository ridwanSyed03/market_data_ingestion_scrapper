from clients.file_clients.base_file_client import BaseFileClient

class AcquisitionsFileClient(BaseFileClient):
    def fetch(self, company_ids=None):
        data = self.read()
        return data if isinstance(data, list) else [data]
