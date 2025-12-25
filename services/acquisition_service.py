from transformers.acquisition_transformer import transform_acquisition

class AcquisitionService:
    """
    Orchestrates acquisitions fetch, transform, and insert
    """

    def __init__(self, acquisitions_client, repository):
        self.acquisitions_client = acquisitions_client
        self.repository = repository

    def run(self, company_ids: list[str]):
        raw_acquisitions = self.acquisitions_client.fetch(company_ids)

        documents = [
            transform_acquisition(acquisition)
            for acquisition in raw_acquisitions
        ]

        self.repository.insert_many(documents)
