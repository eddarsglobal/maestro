from __future__ import annotations

from pathlib import Path

from maestro.autonomous.runtime import AutonomousRuntime
from maestro.autonomous.workers import WorkerSpec
from maestro.autonomous.executor import ExecutionResult

from .event_sourcing import EventSourcedMissionStore
from .leases import LeaseManager
from .checkpoint_manager import AutomaticCheckpointManager
from .op_supervisor import LiveOPSupervisor
from .academy_feedback import OnlineAcademyFeedback
from .council_lifecycle import CouncilLifecycleManager


class MaestroOperatingSystem:
    """
    v0.7 composition root.

    This remains a microkernel: subsystems are separate and replaceable.
    """

    def __init__(self, runtime_dir: str | Path):
        self.runtime_dir = Path(runtime_dir)
        self.leases = LeaseManager()
        self.council_lifecycle = CouncilLifecycleManager()
        self.runtime = AutonomousRuntime(
            self.runtime_dir / "runtime",
            lease_manager=self.leases,
            council_lifecycle=self.council_lifecycle,
        )

        self.event_sourcing = EventSourcedMissionStore(self.runtime.events)
        self.checkpoints = AutomaticCheckpointManager(
            self.runtime.kernel,
            self.runtime_dir / "checkpoints",
        )
        self.op = LiveOPSupervisor(self.runtime.kernel)
        self.academy_feedback = OnlineAcademyFeedback()

    def register_worker(self, worker: WorkerSpec) -> None:
        self.runtime.register_worker(worker)

    def run_one(self, worker_id: str) -> ExecutionResult | None:
        return self.runtime.run_one(worker_id)
