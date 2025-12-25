from repositories.base_repository import BaseRepository
from models.financial_model import Financial

class FinancialRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(
            db=db,
            collection_name="financials",
            model=Financial,
            unique_field="legalEntityId"
        )
