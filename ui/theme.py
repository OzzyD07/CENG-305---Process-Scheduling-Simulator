from __future__ import annotations

DARK_QSS = """
* { font-family: Inter, Segoe UI, Arial; font-size: 12px; }
QWidget { background: #0b1220; color: #e5e7eb; }

QFrame#Card {
  background: #0f1a2e;
  border: 1px solid #1f2a44;
  border-radius: 16px;
}

QFrame#Sidebar {
  background: #0f1a2e;
  border-right: 1px solid #1f2a44;
}

QPushButton {
  background: #111c33;
  border: 1px solid #243252;
  padding: 10px 12px;
  border-radius: 12px;
}
QPushButton:hover { border-color: #3b82f6; }
QPushButton:pressed { background: #0c1426; }

QComboBox, QSpinBox {
  background: #111c33;
  border: 1px solid #243252;
  padding: 8px 10px;
  border-radius: 12px;
}
QComboBox::drop-down { border: 0px; }

QLabel#Title { font-size: 18px; font-weight: 700; }
QLabel#Subtitle { color: #9ca3af; }

QTableWidget {
  background: #0f1a2e;
  border: 1px solid #1f2a44;
  border-radius: 14px;
  gridline-color: #1f2a44;
}
QHeaderView::section {
  background: #111c33;
  color: #e5e7eb;
  border: 1px solid #1f2a44;
  padding: 8px;
}
QTableWidget::item { padding-left: 8px; }

QScrollBar:vertical {
  background: #0f1a2e; width: 12px; margin: 0px;
}
QScrollBar::handle:vertical {
  background: #243252; border-radius: 6px; min-height: 24px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0px; }
"""
