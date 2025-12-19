from __future__ import annotations

from PySide6.QtWidgets import (
    QFileDialog, QFrame, QHBoxLayout, QLabel, QMainWindow, QPushButton,
    QComboBox, QSpinBox, QTableWidget, QVBoxLayout, QWidget
)

from app.services import SchedulerService
from ui.widgets.gantt_widget import GanttWidget
from ui.widgets.metrics_cards import MetricsRow
from ui.widgets.process_table import fill_process_table


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CS305 — Process Scheduling Simulator")
        self.resize(1200, 720)

        self.service = SchedulerService()
        self.processes = []
        self.current_file = ""

        root = QWidget()
        self.setCentralWidget(root)
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(320)
        s_lay = QVBoxLayout(sidebar)
        s_lay.setContentsMargins(16, 16, 16, 16)
        s_lay.setSpacing(12)

        title = QLabel("Scheduler")
        title.setObjectName("Title")

        sub = QLabel("Core algorithms are isolated.\nUI only calls the service layer.")
        sub.setObjectName("Subtitle")

        self.file_lbl = QLabel("No file loaded")
        self.file_lbl.setObjectName("Subtitle")

        btn_load = QPushButton("Load Input File")
        btn_load.clicked.connect(self.on_load)

        self.algo = QComboBox()
        self.algo.addItems(["fcfs", "sjf", "rr", "priority"])

        self.tq = QSpinBox()
        self.tq.setRange(1, 999)
        self.tq.setValue(3)

        btn_run = QPushButton("Run Selected")
        btn_run.clicked.connect(self.on_run_selected)

        btn_all = QPushButton("Run All (Summary)")
        btn_all.clicked.connect(self.on_run_all)

        btn_play = QPushButton("Play Gantt Animation")
        btn_play.clicked.connect(self.on_play)

        s_lay.addWidget(title)
        s_lay.addWidget(sub)
        s_lay.addSpacing(8)
        s_lay.addWidget(self.file_lbl)
        s_lay.addWidget(btn_load)
        s_lay.addSpacing(10)
        s_lay.addWidget(QLabel("Algorithm"))
        s_lay.addWidget(self.algo)
        s_lay.addWidget(QLabel("RR Time Quantum"))
        s_lay.addWidget(self.tq)
        s_lay.addSpacing(10)
        s_lay.addWidget(btn_run)
        s_lay.addWidget(btn_all)
        s_lay.addWidget(btn_play)
        s_lay.addStretch(1)

        content = QWidget()
        c_lay = QVBoxLayout(content)
        c_lay.setContentsMargins(18, 18, 18, 18)
        c_lay.setSpacing(12)

        header = QLabel("Results")
        header.setObjectName("Title")

        hint = QLabel("Gantt chart + metrics + process table")
        hint.setObjectName("Subtitle")

        self.metrics = MetricsRow()
        self.gantt = GanttWidget()

        self.table = QTableWidget()
        self.table.setMinimumHeight(280)

        self.summary = QLabel("")
        self.summary.setObjectName("Subtitle")
        self.summary.setWordWrap(True)

        self.summary_card = QFrame()
        self.summary_card.setObjectName("Card")
        sc_lay = QVBoxLayout(self.summary_card)
        sc_lay.setContentsMargins(14, 12, 14, 12)

        summary_title = QLabel("All Algorithms Summary")
        summary_title.setObjectName("Subtitle")
        sc_lay.addWidget(summary_title)
        sc_lay.addWidget(self.summary)

        c_lay.addWidget(header)
        c_lay.addWidget(hint)
        c_lay.addWidget(self.metrics)
        c_lay.addWidget(self.gantt)
        c_lay.addWidget(self.table, 1)
        c_lay.addWidget(self.summary_card)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(content, 1)

    def on_load(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Select process input file", "", "Text Files (*.txt);;All Files (*)")
        if not path:
            return
        self.current_file = path
        self.processes = self.service.load_processes(path)
        self.file_lbl.setText(f"Loaded: {path.split('/')[-1]}\nProcesses: {len(self.processes)}")
        self.summary.setText("")
        self.table.clear()
        self.gantt.set_timeline([], 0)
        self.gantt.show()
        self.table.show()
        self.summary_card.show()

    def on_run_selected(self) -> None:
        if not self.processes:
            self.summary.setText("Load an input file first.")
            return

        algo = self.algo.currentText()
        tq = self.tq.value()

        result = self.service.run_algorithm(algo, self.processes, tq=tq)
        self.gantt.set_timeline(result.timeline, result.total_time)
        self.metrics.update_metrics(result.avg_waiting, result.avg_turnaround, result.cpu_utilization)
        fill_process_table(self.table, result.per_process)

        self.gantt.show()
        self.table.show()
        self.summary_card.show()
        self.summary.setText(f"Selected run: {result.algorithm}")

    def on_run_all(self) -> None:
        if not self.processes:
            self.summary.setText("Load an input file first.")
            return

        tq = self.tq.value()
        results = self.service.run_all(self.processes, tq=tq)
        best = min(results, key=lambda r: r.avg_waiting) if results else None

        def starvation_tag(algo_name: str) -> str:
            name = algo_name.lower()
            if "sjf" in name or "priority" in name:
                return " <span style='color:#f59e0b;'>⚠️ starvation risk</span>"
            return ""

        def best_tag(r) -> str:
            if best and r.algorithm == best.algorithm:
                return " <span style='color:#22c55e; font-weight:700;'>🏆 best (lowest avg WT)</span>"
            return ""

        lines = []
        lines.append("<div style='line-height:1.35'>")
        lines.append("<span style='color:#9ca3af'>Comparison on the same input (fair test):</span><br><br>")

        for r in results:
            lines.append(
                f"<b>{r.algorithm}</b>"
                f"{best_tag(r)}"
                f"{starvation_tag(r.algorithm)}"
                f"<br>"
                f"&nbsp;&nbsp;Avg WT: <b>{r.avg_waiting:.2f}</b> &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"Avg TAT: <b>{r.avg_turnaround:.2f}</b> &nbsp;&nbsp;|&nbsp;&nbsp; "
                f"CPU Util: <b>{r.cpu_utilization:.2f}%</b>"
                f"<br><br>"
            )

        lines.append("<hr style='border:0;border-top:1px solid #1f2a44;margin:10px 0;'>")
        if best:
            lines.append(
                f"🔎 <b>Insight:</b> This workload favors <b>{best.algorithm}</b> because it produced the lowest average waiting time.<br>"
            )
        lines.append(
            "⚖️ <b>Fairness note:</b> Round Robin is typically fairer (time-slicing), but may increase waiting/turnaround depending on time quantum.<br>"
        )
        lines.append("</div>")

        self.summary.setText("".join(lines))

        self.summary_card.show()
        self.gantt.hide()
        self.table.hide()

    def on_play(self) -> None:
        self.gantt.play_cursor()
