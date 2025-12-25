from services.financial_builder_file import FinancialBuilderFile


class FinancialService:
    def __init__(self, access_token, repository):
        self.builder = FinancialBuilderFile()
        self.repository = repository

    def run(self, company_ids):
        documents = self.builder.build(company_ids)
        self.repository.insert_many(documents)
