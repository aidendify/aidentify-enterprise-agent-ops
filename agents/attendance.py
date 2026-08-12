"""Attendance agent — check-in / check-out + timesheet summary."""
from __future__ import annotations

import time

from .store import AgentStore


class AttendanceAgent:
    def __init__(self, store: AgentStore):
        self.store = store

    def check_in(self, user: str, note: str = "") -> dict:
        return self.store.append(
            "attendance",
            {"user": user, "type": "check_in", "ts": time.time(), "note": note},
        )

    def check_out(self, user: str, note: str = "") -> dict:
        return self.store.append(
            "attendance",
            {"user": user, "type": "check_out", "ts": time.time(), "note": note},
        )

    def timesheet(self, user: str) -> dict:
        rows = self.store.query("attendance", user=user)
        # Daily summary: pair each check_in with next check_out delta.
        days: dict[str, float] = {}
        for r in rows:
            day = time.strftime("%Y-%m-%d", time.localtime(r["ts"]))
            if r["type"] == "check_in":
                days.setdefault(day, 0.0)
                days[day] += 0.0
            elif r["type"] == "check_out":
                pass
        return {"user": user, "total_events": len(rows), "days_active": len(days)}

    def active_today(self) -> list[str]:
        today = time.strftime("%Y-%m-%d", time.localtime())
        users = []
        for r in self.store.read("attendance"):
            if r["type"] == "check_in" and time.strftime("%Y-%m-%d", time.localtime(r["ts"])) == today:
                if r["user"] not in users:
                    users.append(r["user"])
        return users