from __future__ import annotations
from typing import List
from .models import Process

def read_processes(path: str) -> List[Process]:
    processes: List[Process] = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, start=1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split(",")]
            if len(parts) != 4:
                raise ValueError(f"Line {line_no}: Expected 4 comma-separated fields.")
            pid, at, bt, pr = parts
            processes.append(Process(
                pid=str(pid),
                arrival=int(at),
                burst=int(bt),
                priority=int(pr),
            ))
    return processes
