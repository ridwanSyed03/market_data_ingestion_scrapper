from repositories.base_repository import BaseRepository
from models.acquisitions_model import Acquisition

class AcquisitionRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(
            db=db,
            collection_name="acquisitions",
            model=Acquisition,
            unique_field="acquisitionId"
        )
