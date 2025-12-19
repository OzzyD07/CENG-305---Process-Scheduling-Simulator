from __future__ import annotations
from collections import deque
from typing import Deque, Dict, List, Tuple
from ..models import Process, Segment

def schedule_rr(processes: List[Process], tq: int) -> List[Segment]:
    indexed = [(i, p) for i, p in enumerate(processes)]
    indexed.sort(key=lambda x: (x[1].arrival, x[0]))

    remaining: Dict[str, int] = {p.pid: p.burst for p in processes}

    n = len(indexed)
    t = 0
    i = 0
    q: Deque[Tuple[int, Process]] = deque()
    timeline: List[Segment] = []

    while i < n or q:
        while i < n and indexed[i][1].arrival <= t:
            q.append(indexed[i])
            i += 1

        if not q:
            next_arrival = indexed[i][1].arrival
            timeline.append(Segment(t, next_arrival, "IDLE"))
            t = next_arrival
            continue

        idx, p = q.popleft()
        run = min(tq, remaining[p.pid])

        timeline.append(Segment(t, t + run, p.pid))
        t += run
        remaining[p.pid] -= run

        while i < n and indexed[i][1].arrival <= t:
            q.append(indexed[i])
            i += 1

        if remaining[p.pid] > 0:
            q.append((idx, p))

    return _merge_adjacent(timeline)

def _merge_adjacent(tl: List[Segment]) -> List[Segment]:
    if not tl:
        return tl
    out = [tl[0]]
    for seg in tl[1:]:
        last = out[-1]
        if last.pid == seg.pid and last.end == seg.start:
            out[-1] = Segment(last.start, seg.end, last.pid)
        else:
            out.append(seg)
    return out
