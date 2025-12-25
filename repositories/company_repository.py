from repositories.base_repository import BaseRepository
from models.company_model import Company

class CompanyRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(
            db=db,
            collection_name="companies",
            model=Company,
            unique_field="companyId"
        )
