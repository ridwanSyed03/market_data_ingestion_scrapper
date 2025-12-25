from repositories.base_repository import BaseRepository
from models.funding_round_model import FundingRound

class FundingRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(
            db=db,
            collection_name="funding_rounds",
            model=FundingRound
        )
