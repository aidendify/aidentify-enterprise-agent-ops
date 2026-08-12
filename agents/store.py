"""Tiny JSON-backed datastore for the bundled demo agents.

Replace with your RDBMS/object store in production; the agent interface
stays the same. Data never leaves the network (default local file store).
"""
from __future__ import annotations

import json
import threading
from pathlib import Path


class AgentStore:
    def __init__(self, base: str | Path = "./_data"):
        self.base = Path(base)
        self.base.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()

    def _fp(self, collection: str) -> Path:
        return self.base / f"{collection}.json"

    def read(self, collection: str) -> list[dict]:
        with self._lock:
            fp = self._fp(collection)
            if not fp.exists():
                return []
            return json.loads(fp.read_text())

    def append(self, collection: str, record: dict) -> dict:
        with self._lock:
            rows = self.read(collection)
            record["_id"] = len(rows) + 1
            rows.append(record)
            self._fp(collection).write_text(json.dumps(rows, default=str, indent=2))
            return record

    def query(self, collection: str, **filters) -> list[dict]:
        rows = self.read(collection)
        for k, v in filters.items():
            rows = [r for r in rows if r.get(k) == v]
        return rows