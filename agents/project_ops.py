"""Project ops agent — minimal task board (create / list / complete)."""
from __future__ import annotations

from .store import AgentStore


class ProjectOpsAgent:
    def __init__(self, store: AgentStore):
        self.store = store

    def create_task(self, title: str, assignee: str = "", status: str = "open") -> dict:
        return self.store.append(
            "tasks",
            {"title": title, "assignee": assignee, "status": status},
        )

    def list_tasks(self, status: str | None = None) -> dict:
        rows = self.store.read("tasks")
        if status:
            rows = [t for t in rows if t.get("status") == status]
        return {"tasks": rows, "count": len(rows)}

    def complete_task(self, task_id: int) -> dict:
        return self.set_status(task_id, "done")

    def set_status(self, task_id: int, status: str) -> dict:
        tasks = self.store.read("tasks")
        for t in tasks:
            if t.get("_id") == task_id:
                t["status"] = status
        # rewrite (demo simplicity)
        import json as _json
        (self.store.base / "tasks.json").write_text(_json.dumps(tasks, default=str, indent=2))
        return {"ok": True, "task_id": task_id, "status": status}