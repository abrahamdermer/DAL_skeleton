
# DAL (Data Access Layer)

שכבה לגישה לנתונים עם אינטרפייסים + מימושים ל-MongoDB ול-Elasticsearch.

## מבנה
- `i_connect.py` / `i_repository.py` – אינטרפייסים.
- `mongo_connect.py` / `mongo_repository.py` – מימוש MongoDB.
- `es_connect.py` / `es_repository.py` – מימוש Elasticsearch.
- `config.py` – קריאת קונפיג (ENV).
- `exceptions.py` – חריגות כלליות לשכבת DAL.

## שימוש מהיר
```python
from DAL.mongo_repository import MongoRepository
from DAL.es_repository import ESRepository

mongo = MongoRepository("tweets")
res = mongo.find({"author": "bob"})

es = ESRepository("tweets-index")
res2 = es.find({"match": {"text": "hello"}})
```

## משתני סביבה שימושיים
- `MONGO_URI`, `MONGO_DB`, `MONGO_COLLECTION`
- `ES_HOST`, `ES_INDEX`
```
