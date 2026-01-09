import json
from .database import Database
from .table import Table

def load(path="data/db.json"):
    db = Database()
    try:
        with open(path) as f:
            data = json.load(f)
            for name, meta in data.items():
                table = Table(name, meta["columns"], meta["primary_key"])
                table.rows = meta["rows"]
                db.tables[name] = table
    except FileNotFoundError:
        pass
    return db

def save(db, path="data/db.json"):
    with open(path, "w") as f:
        json.dump(
            {
                t: {
                    "columns": db.tables[t].columns,
                    "primary_key": db.tables[t].primary_key,
                    "rows": db.tables[t].rows,
                }
                for t in db.tables
            },
            f,
            indent=2,
        )
