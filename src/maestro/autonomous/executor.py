from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol

from maestro.enums import CouncilId


@dataclass(slots=True)
class ExecutionRequest:
    task_id: str
    council: CouncilId
    action: str
    context: dict[str, Any]
    tools: list[str] = field(default_factory=list)


@dataclass(slots=True)
class ExecutionResult:
    task_id: str
    council: CouncilId
    success: bool
    output: dict[str, Any] = field(default_factory=dict)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    error: str | None = None


class CouncilExecutionAdapter(Protocol):
    council: CouncilId

    def execute(self, request: ExecutionRequest) -> ExecutionResult:
        ...


class CouncilExecutor:
    def __init__(self):
        self._adapters: dict[CouncilId, CouncilExecutionAdapter] = {}

    def register(self, adapter: CouncilExecutionAdapter) -> None:
        if adapter.council in self._adapters:
            raise ValueError(f"Adapter already registered for {adapter.council.value}.")
        self._adapters[adapter.council] = adapter

    def execute(self, request: ExecutionRequest) -> ExecutionResult:
        if request.council not in self._adapters:
            raise KeyError(f"No execution adapter for {request.council.value}")
        # Council outputs cross a constitutional authority boundary. A worker
        # cannot certify success for a different task/council or supply a
        # truthy, non-boolean success flag. Runtime will mark raised errors as
        # failed work; it must never commit a forged successful result.
        result = self._adapters[request.council].execute(request)
        if not isinstance(result, ExecutionResult):
            raise TypeError("Council adapter must return ExecutionResult.")
        if result.task_id != request.task_id or result.council is not request.council:
            raise ValueError("Council execution result identity mismatch.")
        if type(result.success) is not bool:
            raise TypeError("Council execution success must be boolean.")
        if not isinstance(result.output, dict) or not isinstance(result.evidence, list):
            raise TypeError("Council execution result has invalid payload types.")
        if result.error is not None and not isinstance(result.error, str):
            raise TypeError("Council execution error must be text or None.")
        return result
