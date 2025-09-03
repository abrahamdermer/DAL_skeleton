from typing import Any
from .i_repository import IRepository
from .mongo_connect import MongoConnect
from . import config
from .exceptions import OperationError

class MongoRepository(IRepository):
    """Concrete repository for MongoDB collections."""


    def __init__(self, collection_name:str|None = None, conn: MongoConnect|None = None):
        self._conn = conn or MongoConnect()
        self.db = self._conn.connect()
        name = collection_name or config.DEFAULT_MONGO_COLLECTION
        self.collection = self.db[name]

    def insert(self, data: dict[str, Any]) -> Any:
        try:
            return self.collection.insert_one(data).inserted_id
        except Exception as exc:
            raise OperationError(f"Mongo insert failed: {exc}")

    def find(self, query: dict[str, Any]) -> list[Any]:
        try:
            return self.collection.find(query)
        except Exception as exc:
            raise OperationError(f"Mongo find failed: {exc}")

    def update(self, query: dict[str, Any], new_values: dict[str, Any]) -> Any:
        try:
            return self.collection.update_many(query, {"$set": new_values})
        except Exception as exc:
            raise OperationError(f"Mongo update failed: {exc}")

    def delete(self, query: dict[str, Any]) -> Any:
        try:
            return self.collection.delete_many(query)
        except Exception as exc:
            raise OperationError(f"Mongo delete failed: {exc}")
