from transformers.company_transformer import transform_company

class CompanyService:
    """
    Orchestrates company search, fetch, transform, and insert
    """

    def __init__(self, search_client, companies_client, repository):
        self.search_client = search_client
        self.companies_client = companies_client
        self.repository = repository

    def run(self):
        company_ids = self.search_client.fetch_company_ids()
        raw_companies = self.companies_client.fetch(company_ids)

        documents = [
            transform_company(company)
            for company in raw_companies
        ]

        self.repository.insert_many(documents)
        return company_ids
