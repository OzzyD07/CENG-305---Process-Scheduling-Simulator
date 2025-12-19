from __future__ import annotations
from typing import List, Optional

from core.models import Process, ScheduleResult
from core.parser import read_processes
from core.simulator import run


class SchedulerService:
    """
    Application service layer.
    UI/CLI -> Service -> Core
    """

    @staticmethod
    def load_processes(file_path: str) -> List[Process]:
        return read_processes(file_path)

    @staticmethod
    def run_algorithm(
        algorithm: str,
        processes: List[Process],
        tq: Optional[int] = None
    ) -> ScheduleResult:
        return run(algorithm, processes, tq)

    @staticmethod
    def run_all(
        processes: List[Process],
        tq: Optional[int] = None
    ) -> List[ScheduleResult]:
        results: List[ScheduleResult] = []

        results.append(run("fcfs", processes))
        results.append(run("sjf", processes))
        results.append(run("priority", processes))
        results.append(run("rr", processes, tq))

        return results
