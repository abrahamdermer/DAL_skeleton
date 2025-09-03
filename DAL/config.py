
import os

# Centralized configuration (env-first, with sensible defaults for local dev).
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "data")

ES_HOST = os.getenv("ES_HOST", "http://localhost:9200")

# Optional: default names (override in app code as needed)
DEFAULT_MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "items")
DEFAULT_ES_INDEX = os.getenv("ES_INDEX", "items-index")
