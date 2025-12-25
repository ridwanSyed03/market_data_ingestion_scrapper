from pymongo.errors import DuplicateKeyError, BulkWriteError
from pymongo import ASCENDING


class BaseRepository:
    """
    Base MongoDB repository (NO DB-level schema validation)
    """

    def __init__(self, db, collection_name: str, model=None, unique_field: str = None):
        self.db = db
        self.collection = db[collection_name]
        self.model = model
        self.unique_field = unique_field

        # Create unique index if provided
        if unique_field:
            self.collection.create_index(
                [(unique_field, ASCENDING)],
                unique=True,
                name=f"unique_{unique_field}"
            )

    def insert_one(self, document: dict):
        if self.model:
            document = self.model(**document).model_dump(exclude_none=True)

        try:
            return self.collection.insert_one(document)

        except DuplicateKeyError:
            # Return structured duplicate info instead of misleading print
            return {
                "status": "duplicate",
                "field": self.unique_field,
                "value": document.get(self.unique_field)
            }

    def insert_many(self, documents: list):
        if not documents:
            return None

        if self.model:
            documents = [
                self.model(**doc).model_dump(exclude_none=True)
                for doc in documents
            ]

        try:
            result = self.collection.insert_many(documents, ordered=False)
            return {
                "status": "inserted",
                "inserted_count": len(result.inserted_ids)
            }

        except BulkWriteError as e:
            # Filter only duplicate key errors (11000)
            duplicates = [
                err for err in e.details.get("writeErrors", [])
                if err.get("code") == 11000
            ]

            inserted = e.details.get("nInserted", 0)

            return {
                "status": "partial",
                "inserted_count": inserted,
                "duplicate_count": len(duplicates),
                "duplicates": [
                    {
                        "field": list(err["keyPattern"].keys())[0],
                        "value": list(err["keyValue"].values())[0],
                    }
                    for err in duplicates
                ],
            }

        except Exception:
            # Any other error should still raise normally
            raise


