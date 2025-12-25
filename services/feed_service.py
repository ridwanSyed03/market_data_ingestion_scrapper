from transformers.feed_transformer import transform_feed

class FeedService:
    """
    Orchestrates feeds fetch, transform, and insert
    """

    def __init__(self, feeds_client, repository):
        self.feeds_client = feeds_client
        self.repository = repository

    def run(self, company_ids: list[str]):
        raw_feeds = self.feeds_client.fetch(company_ids)

        documents = [
            transform_feed(feed)
            for feed in raw_feeds
        ]

        self.repository.insert_many(documents)
