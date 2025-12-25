from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from config.settings import MONGO_URI

def mongo_client():
    try:
        client = MongoClient(
            MONGO_URI,
            serverSelectionTimeoutMS=5000
        )
        client.admin.command("ping")
        print("✅ MongoDB connected")
        return client
    except ConnectionFailure as e:
        print("❌ MongoDB connection failed")
        raise e
