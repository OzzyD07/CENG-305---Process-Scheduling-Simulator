# CENG-305 – Process Scheduling Simulator (Executable Version)

This project was developed for the **CENG-305 – Operating Systems** course.
It is a CPU scheduling simulator that compares different scheduling algorithms
using a graphical user interface.

The main goal of the project is to understand how different scheduling
algorithms behave and how they affect waiting time, turnaround time,
and CPU utilization.

---

## Executable (.exe) Version

An executable version of the application is provided for convenience.

📁 Location:
- The executable file is located inside the **dist/** folder.

▶️ To run:
- Open the `dist` folder
- Double-click the `.exe` file
- No Python installation is required

---

## Implemented Scheduling Algorithms

The simulator includes the following algorithms:

- First-Come, First-Served (FCFS)
- Shortest Job First (SJF) – Non-preemptive
- Priority Scheduling – Non-preemptive
- Round Robin (RR) – Preemptive (configurable time quantum)

---

## Features

- Load process data from a text file
- Select scheduling algorithm
- Set time quantum for Round Robin
- Visual Gantt chart representation
- Process table with calculated metrics
- Animated metric cards
- "Run All" mode for comparing all algorithms at once

---

## Input File Format

Each line in the input file represents one process:

Process_ID, Arrival_Time, Burst_Time, Priority

Example:

P1, 0, 8, 3
P2, 1, 4, 1
P3, 2, 9, 4
P4, 3, 5, 2

---

## Project Structure (Simplified)

- core/        → Scheduling algorithms and simulation logic
- app/         → Application and service layer
- ui/          → Graphical user interface
- dist/        → Executable (.exe) output

The scheduling algorithms are completely separated from the UI.
The UI only communicates with the core logic through a service layer.

---

## Notes

- Context switch time is assumed to be zero
- Tie-breaking is done using FCFS where applicable
- The project was developed individually
- The executable was generated after implementing and testing the core logic

---

## Course Information

Course: CENG-305 – Operating Systems  
Assignment: Process Scheduling Simulator  
Language: Python  
GUI Framework: PySide6

