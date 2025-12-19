from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass(frozen=True)
class Process:
    pid: str
    arrival: int
    burst: int
    priority: int

@dataclass(frozen=True)
class Segment:
    start: int
    end: int
    pid: str

@dataclass
class ProcessMetrics:
    finish: int
    turnaround: int
    waiting: int

@dataclass
class ScheduleResult:
    algorithm: str
    timeline: List[Segment]
    per_process: Dict[str, ProcessMetrics]
    avg_turnaround: float
    avg_waiting: float
    cpu_utilization: float
    total_time: int
    idle_time: int
