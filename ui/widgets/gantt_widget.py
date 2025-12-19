from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, List

from PySide6.QtCore import QEasingCurve, QObject, Property, QPropertyAnimation, QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QFontMetrics, QPainter, QPen
from PySide6.QtWidgets import QFrame

@dataclass(frozen=True)
class GanttSeg:
    start: int
    end: int
    pid: str

class _AnimFloat(QObject):
    def __init__(self):
        super().__init__()
        self._x = 0.0
        self.on_change = None

    def getX(self) -> float:
        return self._x

    def setX(self, v: float) -> None:
        self._x = v
        if self.on_change:
            self.on_change(v)

    x = Property(float, getX, setX)

class GanttWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("Card")
        self.setMinimumHeight(160)

        self._timeline: List[GanttSeg] = []
        self._total = 0
        self._cursor_x = 0.0

        self._pid_colors: Dict[str, QColor] = {}

        self._anim_obj = _AnimFloat()
        self._anim_obj.on_change = self._on_cursor_change
        self._cursor_anim = QPropertyAnimation(self._anim_obj, b"x", self)
        self._cursor_anim.setDuration(800)
        self._cursor_anim.setEasingCurve(QEasingCurve.OutCubic)

    def set_timeline(self, timeline: List, total_time: int) -> None:
        self._timeline = [GanttSeg(s.start, s.end, s.pid) for s in timeline]
        self._total = max(total_time, 1)
        self._pid_colors = {}
        self._cursor_x = 0.0
        self._anim_obj.setX(0.0)
        self.update()

    def play_cursor(self) -> None:
        self._cursor_anim.stop()
        self._cursor_anim.setStartValue(0.0)
        self._cursor_anim.setEndValue(float(self.width()))
        self._cursor_anim.start()

    def _on_cursor_change(self, v: float) -> None:
        self._cursor_x = float(v)
        self.update()

    def _color_for_pid(self, pid: str) -> QColor:
        if pid == "IDLE":
            return QColor("#334155")
        if pid in self._pid_colors:
            return self._pid_colors[pid]
        h = abs(hash(pid)) % 360
        c = QColor()
        c.setHsv(h, 180, 220)
        self._pid_colors[pid] = c
        return c

    def paintEvent(self, event) -> None:
        super().paintEvent(event)
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)

        rect = self.rect().adjusted(14, 14, -14, -14)

        p.setPen(QPen(QColor("#1f2a44")))
        p.drawRoundedRect(QRectF(rect), 14, 14)

        if not self._timeline:
            p.setPen(QColor("#9ca3af"))
            p.drawText(rect, Qt.AlignCenter, "Load a file and Run to see the Gantt chart")
            return

        bar_rect = QRectF(rect.left()+12, rect.top()+32, rect.width()-24, 44)
        p.setPen(QColor("#9ca3af"))
        p.drawText(QRectF(rect.left()+12, rect.top()+8, rect.width()-24, 20), Qt.AlignLeft, "Gantt Timeline")

        for seg in self._timeline:
            x1 = bar_rect.left() + (seg.start / self._total) * bar_rect.width()
            x2 = bar_rect.left() + (seg.end / self._total) * bar_rect.width()
            w = max(2.0, x2 - x1)

            color = self._color_for_pid(seg.pid)
            p.setBrush(QBrush(color))
            p.setPen(QPen(QColor("#0b1220"), 1))
            p.drawRoundedRect(QRectF(x1, bar_rect.top(), w, bar_rect.height()), 10, 10)

            p.setPen(QColor("#0b1220") if seg.pid != "IDLE" else QColor("#e5e7eb"))
            fm = QFontMetrics(p.font())
            text = seg.pid
            if fm.horizontalAdvance(text) < w - 10:
                p.drawText(QRectF(x1, bar_rect.top(), w, bar_rect.height()), Qt.AlignCenter, text)

        p.setPen(QColor("#9ca3af"))
        p.drawText(QRectF(bar_rect.left(), bar_rect.bottom()+10, 80, 20), Qt.AlignLeft, "0")
        p.drawText(QRectF(bar_rect.center().x()-40, bar_rect.bottom()+10, 80, 20), Qt.AlignCenter, str(self._total//2))
        p.drawText(QRectF(bar_rect.right()-80, bar_rect.bottom()+10, 80, 20), Qt.AlignRight, str(self._total))

        if self._cursor_x > 0:
            cx = min(bar_rect.right(), max(bar_rect.left(), bar_rect.left() + (self._cursor_x / self.width()) * bar_rect.width()))
            p.setPen(QPen(QColor("#e5e7eb"), 2))
            p.drawLine(int(cx), int(bar_rect.top()-6), int(cx), int(bar_rect.bottom()+28))
