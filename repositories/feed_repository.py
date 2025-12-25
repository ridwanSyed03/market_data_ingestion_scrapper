from repositories.base_repository import BaseRepository
from models.feed_model import Feed

class FeedRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(
            db=db,
            collection_name="feeds",
            model=Feed,
            unique_field="feedId"
        )

