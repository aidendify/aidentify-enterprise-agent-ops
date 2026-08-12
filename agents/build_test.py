"""Build/test agent — run a repo's test command.

Execution is delegated to the registry's `code.run_tests` **high-risk** tool,
so in the full governed flow (AgentRuntime.execute) it passes through the
human-approval gate. This agent is the thin workflow wrapper; the demo CLI
(`scripts/demo.py`) shows the complete approval-gate flow.
"""
from __future__ import annotations

from ..core.tools import ToolRegistry, ToolError
from ..core.gates import ApprovalRequired, ApprovalDenied
from ..core.audit import AuditLog
from ..core.auth import RBAC
from ..core.task_queue import AgentRuntime, Task


class BuildTestAgent:
    def __init__(self, registry: ToolRegistry):
        self.registry = registry

    def tool(self):
        return self.registry.get("code.run_tests")


def build_test_gateflow(runtime: AgentRuntime, principal, cmd, cwd=None):
    """Drive `code.run_tests` through the approval gate end to end.

    Returns (result, req_id, approved) and raises ApprovalRequired /
    ApprovalDenied as a resolver would see them.
    """
    task = Task(tool_name="code.run_tests", args={"cmd": cmd, "cwd": cwd}, principal=principal)
    try:
        return runtime.execute(task), None, None
    except ApprovalRequired as req:
        return req, req.request_id, None
    except ApprovalDenied as den:
        raise den
    except ToolError as te:
        raise te