from transformers.funding_transformer import transform_fundings

class FundingService:
    """
    Orchestrates funding rounds fetch, transform, and insert
    """

    def __init__(self, fundings_client, repository):
        self.fundings_client = fundings_client
        self.repository = repository

    def run(self, company_ids: list[str]):
        raw_fundings = self.fundings_client.fetch(company_ids)

        documents = [
            transform_fundings(funding)
            for funding in raw_fundings
        ]

        self.repository.insert_many(documents)
