from __future__ import annotations
from PySide6.QtCore import QEasingCurve, QObject, Property, QPropertyAnimation
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout

class _AnimNumber(QObject):
    def __init__(self):
        super().__init__()
        self._value = 0.0
        self.on_change = None

    def getValue(self) -> float:
        return self._value

    def setValue(self, v: float) -> None:
        self._value = v
        if self.on_change:
            self.on_change(v)

    value = Property(float, getValue, setValue)

class MetricCard(QFrame):
    def __init__(self, title: str, suffix: str = "", decimals: int = 2, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")

        self._suffix = suffix
        self._decimals = decimals

        self.title = QLabel(title)
        self.title.setObjectName("Subtitle")
        self.value = QLabel("0")
        self.value.setStyleSheet("font-size: 22px; font-weight: 800;")

        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 12, 14, 12)
        lay.setSpacing(6)
        lay.addWidget(self.title)
        lay.addWidget(self.value)

        self._anim_obj = _AnimNumber()
        self._anim_obj.on_change = self._render_value
        self._anim = QPropertyAnimation(self._anim_obj, b"value", self)
        self._anim.setDuration(500)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)

    def _render_value(self, v: float) -> None:
        fmt = f"{{:.{self._decimals}f}}"
        self.value.setText(fmt.format(v) + self._suffix)

    def set_value_animated(self, target: float) -> None:
        self._anim.stop()
        self._anim.setStartValue(self._anim_obj.getValue())
        self._anim.setEndValue(float(target))
        self._anim.start()

class MetricsRow(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent; border: none;")
        lay = QHBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(12)

        self.avg_wt = MetricCard("Average Waiting Time", suffix="", decimals=2)
        self.avg_tat = MetricCard("Average Turnaround Time", suffix="", decimals=2)
        self.util = MetricCard("CPU Utilization", suffix="%", decimals=2)

        lay.addWidget(self.avg_wt, 1)
        lay.addWidget(self.avg_tat, 1)
        lay.addWidget(self.util, 1)

    def update_metrics(self, avg_wt: float, avg_tat: float, util: float) -> None:
        self.avg_wt.set_value_animated(avg_wt)
        self.avg_tat.set_value_animated(avg_tat)
        self.util.set_value_animated(util)
