import json, sqlite3
from contextlib import contextmanager
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS datasets(id INTEGER PRIMARY KEY, name TEXT, source TEXT,
 licence TEXT, collected_on TEXT, data_tier TEXT, sample_size INTEGER,
 added_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS analyses(id INTEGER PRIMARY KEY,
 dataset_id INTEGER NOT NULL REFERENCES datasets(id), kind TEXT,
 results_json TEXT, run_at TEXT DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS models(id INTEGER PRIMARY KEY, name TEXT, version TEXT, metadata_json TEXT);
CREATE TABLE IF NOT EXISTS experiments(id INTEGER PRIMARY KEY, name TEXT, config_json TEXT,
 created_at TEXT DEFAULT CURRENT_TIMESTAMP);
"""

class Database:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as con:
            con.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        con = sqlite3.connect(self.path)
        con.execute("PRAGMA foreign_keys=ON")
        try:
            with con:  # commit, or roll back on error
                yield con
        finally:
            con.close()

    def add_dataset(self, prov, sample_size: int) -> int:
        with self.connect() as con:
            cur = con.execute(
                "INSERT INTO datasets(name,source,licence,collected_on,data_tier,sample_size)"
                " VALUES(?,?,?,?,?,?)",
                (prov.name, prov.source, prov.licence, str(prov.collected_on),
                 prov.data_tier, sample_size))
            return cur.lastrowid

    def add_analysis(self, dataset_id: int, kind: str, results: dict) -> None:
        with self.connect() as con:
            con.execute("INSERT INTO analyses(dataset_id,kind,results_json) VALUES(?,?,?)",
                        (dataset_id, kind, json.dumps(results)))
