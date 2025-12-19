from __future__ import annotations
from typing import Dict, List
from .models import Process, Segment, ProcessMetrics, ScheduleResult

def compute_result(algorithm: str, processes: List[Process], timeline: List[Segment]) -> ScheduleResult:
    finish: Dict[str, int] = {p.pid: None for p in processes}

    total_time = timeline[-1].end if timeline else 0
    idle_time = sum(seg.end - seg.start for seg in timeline if seg.pid == "IDLE")

    for seg in timeline:
        if seg.pid != "IDLE":
            finish[seg.pid] = seg.end

    per_proc: Dict[str, ProcessMetrics] = {}
    for p in processes:
        if finish[p.pid] is None:
            raise RuntimeError(f"Process {p.pid} never finished (bug in scheduler).")
        tat = finish[p.pid] - p.arrival
        wt = tat - p.burst
        per_proc[p.pid] = ProcessMetrics(
            finish=finish[p.pid],
            turnaround=tat,
            waiting=wt
        )

    n = len(processes)
    avg_tat = sum(per_proc[p.pid].turnaround for p in processes) / n if n else 0.0
    avg_wt  = sum(per_proc[p.pid].waiting for p in processes) / n if n else 0.0
    cpu_util = ((total_time - idle_time) / total_time * 100.0) if total_time > 0 else 0.0

    return ScheduleResult(
        algorithm=algorithm,
        timeline=timeline,
        per_process=per_proc,
        avg_turnaround=avg_tat,
        avg_waiting=avg_wt,
        cpu_utilization=cpu_util,
        total_time=total_time,
        idle_time=idle_time,
    )
