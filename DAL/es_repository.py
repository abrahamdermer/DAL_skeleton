
from typing import Any, Iterable, Mapping, Optional
from .i_repository import IRepository
from .es_connect import ESConnect
from . import config
from .exceptions import OperationError

class ESRepository(IRepository):
    """Concrete repository for Elasticsearch indices."""
    def __init__(self, index_name:str|None = None, conn: ESConnect|None = None):
        self._conn = conn or ESConnect()
        self.client = self._conn.connect()
        self.index = index_name or config.DEFAULT_ES_INDEX

    def insert(self, data: dict[str, Any]) -> Any:
        try:
            return self.client.index(index=self.index, document=data)
        except Exception as exc:
            raise OperationError(f"ES index (insert) failed: {exc}")

    def find(self, query:dict[str, Any]) ->Any:
        try:
            # ES expects a 'query' body for search
            return self.client.search(index=self.index, query=query)
        except Exception as exc:
            raise OperationError(f"ES search failed: {exc}")

    def update(self, query: dict[str, Any], new_values:dict[str, Any]) -> Any:
        # Bulk update via update_by_query with a painless script
        try:
            script = {
                "source": "; ".join([f"ctx._source.{k} = params.{k}" for k in new_values.keys()]),
                "params": new_values,
            }
            body = {"query": query, "script": script}
            return self.client.update_by_query(index=self.index, body=body, conflicts="proceed")
        except Exception as exc:
            raise OperationError(f"ES update_by_query failed: {exc}")

    def delete(self, query: dict[str, Any]) -> Any:
        try:
            return self.client.delete_by_query(index=self.index, body={"query": dict(query)})
        except Exception as exc:
            raise OperationError(f"ES delete_by_query failed: {exc}")
