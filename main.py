# from config.mongo import mongo_client
# from config.settings import (
#     ACCESS_TOKEN,
#     COMPANIES_API,
#     FUNDING_ROUNDS_API,
#     ACQUISITIONS_API,
#     FEEDS_API
# )

# from clients.companies_search_client import CompaniesSearchClient
# from clients.companies_client import CompaniesClient
# from clients.fundings_client import FundingsClient
# from clients.acquisitions_client import AcquisitionsClient
# from clients.feeds_client import FeedsClient
# from clients.financials_client import FinancialsClient

# from repositories.company_repository import CompanyRepository
# from repositories.funding_repository import FundingRepository
# from repositories.acquisition_repository import AcquisitionRepository
# from repositories.feed_repository import FeedRepository
# from repositories.financial_repository import FinancialRepository

# from services.company_service import CompanyService
# from services.funding_service import FundingService
# from services.acquisition_service import AcquisitionService
# from services.feed_service import FeedService
# from services.financial_service import FinancialService


# def main():
#     db = mongo_client()["market_data"]

#     # --- COMPANY PIPELINE ---
#     search_client = CompaniesSearchClient(COMPANIES_API, ACCESS_TOKEN)
#     companies_client = CompaniesClient(COMPANIES_API, ACCESS_TOKEN)

#     company_service = CompanyService(
#         search_client,
#         companies_client,
#         CompanyRepository(db)
#     )

#     company_ids = company_service.run()

#     # --- FUNDING PIPELINE ---
#     FundingService(
#         FundingsClient(FUNDING_ROUNDS_API, ACCESS_TOKEN),
#         FundingRepository(db)
#     ).run(company_ids)

#     # --- ACQUISITIONS PIPELINE ---
#     AcquisitionService(
#         AcquisitionsClient(ACQUISITIONS_API, ACCESS_TOKEN),
#         AcquisitionRepository(db)
#     ).run(company_ids)

#     # --- FEEDS PIPELINE ---
#     FeedService(
#         FeedsClient(FEEDS_API, ACCESS_TOKEN),
#         FeedRepository(db)
#     ).run(company_ids)

#     # --- FINANCIAL PIPELINE ---
#     FinancialService(
#         FinancialsClient(ACCESS_TOKEN),
#         FinancialRepository(db)
#     ).run(company_ids)


# if __name__ == "__main__":
#     main()


from config.mongo import mongo_client

from clients.file_clients.companies_search_file_client import CompaniesSearchFileClient
from clients.file_clients.companies_file_client import CompaniesFileClient
from clients.file_clients.fundings_file_client import FundingsFileClient
from clients.file_clients.acquisitions_file_client import AcquisitionsFileClient
from clients.file_clients.feeds_file_client import FeedsFileClient

from repositories.company_repository import CompanyRepository
from repositories.funding_repository import FundingRepository
from repositories.acquisition_repository import AcquisitionRepository
from repositories.feed_repository import FeedRepository
from repositories.financial_repository import FinancialRepository

from services.company_service import CompanyService
from services.funding_service import FundingService
from services.acquisition_service import AcquisitionService
from services.feed_service import FeedService
from services.financial_service import FinancialService
from services.financial_builder_file import FinancialBuilderFile


def main():
    db = mongo_client()["market_data"]

    # ---- COMPANIES ----
    company_ids = CompanyService(
        CompaniesSearchFileClient("dummy_data/companies_search.json"),
        CompaniesFileClient("dummy_data/companies.json"),
        CompanyRepository(db)
    ).run()

    # ---- FUNDING ----
    FundingService(
        FundingsFileClient("dummy_data/fundings.json"),
        FundingRepository(db)
    ).run(company_ids)

    # ---- ACQUISITIONS ----
    AcquisitionService(
        AcquisitionsFileClient("dummy_data/acquisitions.json"),
        AcquisitionRepository(db)
    ).run(company_ids)

    # ---- FEEDS ----
    FeedService(
        FeedsFileClient("dummy_data/feeds.json"),
        FeedRepository(db)
    ).run(company_ids)

    # ---- FINANCIALS ----
    financial_docs = FinancialBuilderFile(
        "dummy_data/financial_timeseries"
    ).build()

    FinancialRepository(db).insert_many(financial_docs)


if __name__ == "__main__":
    main()
