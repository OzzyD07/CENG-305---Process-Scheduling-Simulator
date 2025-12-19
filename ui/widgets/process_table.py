from __future__ import annotations
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem

def fill_process_table(table: QTableWidget, per_process: dict) -> None:
    rows = len(per_process)
    table.setRowCount(rows)
    table.setColumnCount(4)
    table.setHorizontalHeaderLabels(["Process", "Finish", "Turnaround", "Waiting"])

    for r, (pid, m) in enumerate(per_process.items()):
        table.setItem(r, 0, QTableWidgetItem(str(pid)))
        table.setItem(r, 1, QTableWidgetItem(str(m.finish)))
        table.setItem(r, 2, QTableWidgetItem(str(m.turnaround)))
        table.setItem(r, 3, QTableWidgetItem(str(m.waiting)))

    table.resizeColumnsToContents()
