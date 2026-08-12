"""Access & login tracker — audit logins, flag drift (no recent login / excess grants)."""
from __future__ import annotations

import time

# Accounts: user -> {last_login_epoch, grants:[...]}
_ACCOUNTS = {
    "alice": {"last_login": 1774000000, "grants": ["ops:attendance", "ops:reports"]},
    "bob": {"last_login": 1600000000, "grants": ["ops:attendance", "ops:access", "ops:deploy"]},
    "carol": {"last_login": 1775000000, "grants": ["ops:reports"]},
}


class AccessTrackerAgent:
    STALE_AFTER_DAYS = 30

    def __init__(self, store=None):
        self.store = store

    def record_login(self, user: str) -> dict:
        if user in _ACCOUNTS:
            _ACCOUNTS[user]["last_login"] = time.time()
        else:
            _ACCOUNTS[user] = {"last_login": time.time(), "grants": []}
        return {"ok": True, "user": user, "ts": time.time()}

    def report_drift(self) -> dict:
        now = time.time()
        stale, excess = [], []
        for user, acc in _ACCOUNTS.items():
            if (now - acc["last_login"]) > self.STALE_AFTER_DAYS * 86400:
                stale.append(user)
            # example: deploy scope should only be on recently active accounts
            if "ops:deploy" in acc["grants"] and user in stale:
                excess.append({"user": user, "flag": "deploy grant on stale account"})
        return {
            "stale_accounts": stale,
            "excess_grants": excess,
            "checked": list(_ACCOUNTS),
        }

    def grant(self, user: str, scope: str) -> dict:
        if scope not in _ACCOUNTS.get(user, {}).get("grants", []):
            _ACCOUNTS.setdefault(user, {"last_login": time.time(), "grants": []})["grants"].append(scope)
        return {"ok": True, "user": user, "grants": _ACCOUNTS.get(user, {}).get("grants", [])}