"""FastAPI service — governed agent API surface.

Entrypoint: uvicorn api.main:app. In the bundled demo it runs without an
external LLM (core logic is tool/registry driven). Production wires an
in-network OpenAI-compatible endpoint via .env LLM_BASE_URL.
"""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from ..core.audit import AuditLog
from ..core.auth import Authenticator, RBAC
from ..core.gates import ApprovalRequired, Gate
from ..core.tools import ToolRegistry
from ..core.task_queue import AgentRuntime, Task

ROOT = Path(__file__).resolve().parents[1]

app = FastAPI(title="Enterprise Agent Ops", version="0.1.0")

# --- bootstrap singletons ---------------------------------------------
_rbac = RBAC(ROOT / "config" / "entitlements.yaml")
_audit = AuditLog(str(ROOT / "_data" / "audit.log"))
_gate = Gate(_audit)
_registry = ToolRegistry()
_auth = Authenticator(_rbac, allowlist={
    "employee-demo-token": "employee",
    "manager-demo-token": "manager",
})
_runtime = AgentRuntime(_registry, _rbac, _audit, _gate)
audit_path = str(ROOT / "_data" / "audit.log")


class RunRequest(BaseModel):
    tool: str
    args: dict = {}


class ApproveRequest(BaseModel):
    approver: str
    approve: bool
    reason: str = ""


def _principal(token: str = Header(default="")):
    if not token:
        raise HTTPException(401, "missing token")
    try:
        return _auth.authenticate(token)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(401, str(exc)) from exc


@app.get("/health")
def health():
    _audit.verify()
    return {"status": "ok", "tools": len(_registry.allowlist())}


@app.post("/run")
def run(req: RunRequest, authorization: str = Header(default="")):
    token = authorization.removeprefix("Bearer ").strip()
    principal = _principal(authorization.removeprefix("Bearer ").strip())
    task = Task(tool_name=req.tool, args=req.args, principal=principal)
    try:
        return {"result": _runtime.execute(task)}
    except PermissionError as exc:
        raise HTTPException(403, str(exc)) from exc
    except ApprovalRequired as areq:
        raise HTTPException(409, {"request_id": areq.request_id, "message": str(areq)}) from areq


@app.get("/audit")
def audit(event: str | None = None, authorization: str = Header(default="")):
    principal = _principal(authorization.removeprefix("Bearer ").strip())
    if not principal.can("audit:read") and not principal.can("ops:reports"):
        raise HTTPException(403, "not allowed to read audit log")
    return {"records": _audit.read(event)}


@app.get("/gate/pending")
def pending(authorization: str = Header(default="")):
    _principal(authorization.removeprefix("Bearer ").strip())
    return {"pending": _gate.pending_list()}


@app.post("/gate/{req_id}/decide")
def decide(req_id: str, req: ApproveRequest, authorization: str = Header(default="")):
    _principal(authorization.removeprefix("Bearer ").strip())
    try:
        return _gate.decide(req_id, req.approver, req.approve, req.reason)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(400, str(exc)) from exc