from __future__ import annotations
from typing import List, Optional
from .models import Process, Segment, ScheduleResult
from .metrics import compute_result

from .algorithms.fcfs import schedule_fcfs
from .algorithms.sjf import schedule_sjf
from .algorithms.rr import schedule_rr
from .algorithms.priority import schedule_priority

def run(algorithm: str, processes: List[Process], tq: Optional[int] = None) -> ScheduleResult:
    algo = algorithm.strip().lower()

    if algo == "fcfs":
        timeline = schedule_fcfs(processes)
        return compute_result("FCFS", processes, timeline)

    if algo == "sjf":
        timeline = schedule_sjf(processes)
        return compute_result("SJF (Non-preemptive)", processes, timeline)

    if algo in ("rr", "roundrobin", "round_robin"):
        if tq is None or tq <= 0:
            raise ValueError("Round Robin requires a positive time quantum (tq).")
        timeline = schedule_rr(processes, tq)
        return compute_result(f"Round Robin (tq={tq})", processes, timeline)

    if algo in ("priority", "prio"):
        timeline = schedule_priority(processes)
        return compute_result("Priority (Non-preemptive)", processes, timeline)

    raise ValueError(f"Unknown algorithm: {algorithm}")

