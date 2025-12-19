from __future__ import annotations
from typing import List
from ..models import Process, Segment

def schedule_priority(processes: List[Process]) -> List[Segment]:
    indexed = [(i, p) for i, p in enumerate(processes)]
    indexed.sort(key=lambda x: (x[1].arrival, x[0]))

    n = len(indexed)
    t = 0
    i = 0
    ready: List[tuple[int, Process]] = []
    timeline: List[Segment] = []

    while i < n or ready:
        while i < n and indexed[i][1].arrival <= t:
            ready.append(indexed[i])
            i += 1

        if not ready:
            next_arrival = indexed[i][1].arrival
            timeline.append(Segment(t, next_arrival, "IDLE"))
            t = next_arrival
            continue

        ready.sort(key=lambda x: (x[1].priority, x[1].arrival, x[0]))
        _, p = ready.pop(0)

        timeline.append(Segment(t, t + p.burst, p.pid))
        t += p.burst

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
