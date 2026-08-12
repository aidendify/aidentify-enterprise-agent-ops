"""Daily report agent — one digest per user from the day's activity."""
from __future__ import annotations

import time


class DailyReportAgent:
    def __init__(self, store):
        self.store = store

    def generate(self, user: str) -> dict:
        today = time.strftime("%Y-%m-%d", time.localtime())
        all_events = self.store.read("activity")
        mine = [
            e
            for e in all_events
            if e.get("user") == user and time.strftime("%Y-%m-%d", time.localtime(e.get("ts", 0))) == today
        ]
        by_type: dict[str, int] = {}
        for e in mine:
            by_type[e.get("type", "unknown")] = by_type.get(e.get("type", "unknown"), 0) + 1
        return {
            "user": user,
            "date": today,
            "event_count": len(mine),
            "breakdown": by_type,
            "summary": f"{len(mine)} logged activity events [{', '.join(f'{k}={v}' for k, v in by_type.items())}]",
        }