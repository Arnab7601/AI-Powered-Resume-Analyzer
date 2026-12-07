import os
from datetime import datetime, timezone
from pymongo import MongoClient
from pymongo.errors import PyMongoError

_client = None
_collection = None

def get_collection():
    global _client, _collection
    uri = os.getenv("MONGODB_URI", "")
    if not uri:
        return None
    try:
        if _collection is None:
            _client = MongoClient(uri, serverSelectionTimeoutMS=1200)
            _client.admin.command("ping")
            db_name = os.getenv("MONGODB_DATABASE", "resume_analyzer")
            _collection = _client[db_name]["analyses"]
        return _collection
    except PyMongoError:
        return None

def save_analysis(document: dict) -> bool:
    collection = get_collection()
    if collection is None:
        return False
    try:
        document["created_at"] = datetime.now(timezone.utc)
        collection.insert_one(document)
        return True
    except PyMongoError:
        return False
