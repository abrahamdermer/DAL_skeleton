
from elasticsearch import Elasticsearch
from .i_connect import IConnect
from . import config
from .exceptions import ConnectionError

class ESConnect(IConnect):
    """Elasticsearch connection manager."""
    def __init__(self, host: str|None = None):
        self.host = host or config.ES_HOST
        self.client = None

    def connect(self):
        try:
            if self.client is None:
                self.client = Elasticsearch(self.host)
            return self.client
        except Exception as exc:
            raise ConnectionError(f"Failed connecting to Elasticsearch at {self.host}: {exc}")

    def close(self) -> None:
        if self.client is not None:
            try:
                self.client.transport.close()
            finally:
                self.client = None
