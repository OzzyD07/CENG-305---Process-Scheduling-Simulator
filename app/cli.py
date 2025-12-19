from __future__ import annotations
import argparse
from typing import List

from core.models import ScheduleResult
from .services import SchedulerService


def print_gantt(result: ScheduleResult) -> None:
    line = ""
    for seg in result.timeline:
        line += f"[{seg.start}]--{seg.pid}--"
    line += f"[{result.total_time}]"
    print("Gantt Chart:")
    print(line)


def print_table(result: ScheduleResult) -> None:
    print("\nProcess | Finish | Turnaround | Waiting")
    print("---------------------------------------")
    for pid, m in result.per_process.items():
        print(f"{pid:<7} | {m.finish:<6} | {m.turnaround:<10} | {m.waiting}")


def print_summary(result: ScheduleResult) -> None:
    print(f"\nAverage Turnaround Time: {result.avg_turnaround:.2f}")
    print(f"Average Waiting Time   : {result.avg_waiting:.2f}")
    print(f"CPU Utilization        : {result.cpu_utilization:.2f}%")


def print_result(result: ScheduleResult) -> None:
    print(f"\n--- Scheduling Algorithm: {result.algorithm} ---")
    print_gantt(result)
    print_table(result)
    print_summary(result)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Process Scheduling Simulator (CLI)"
    )
    parser.add_argument("input", help="Input process file")
    parser.add_argument(
        "--algo",
        choices=["fcfs", "sjf", "priority", "rr", "all"],
        default="all",
        help="Scheduling algorithm"
    )
    parser.add_argument(
        "--tq",
        type=int,
        default=3,
        help="Time quantum for Round Robin"
    )

    args = parser.parse_args()

    service = SchedulerService()
    processes = service.load_processes(args.input)

    if args.algo == "all":
        results = service.run_all(processes, tq=args.tq)
        for res in results:
            print_result(res)
    else:
        result = service.run_algorithm(args.algo, processes, tq=args.tq)
        print_result(result)


if __name__ == "__main__":
    main()
