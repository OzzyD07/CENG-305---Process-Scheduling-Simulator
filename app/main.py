from __future__ import annotations
import sys
from PySide6.QtWidgets import QApplication

from ui.theme import DARK_QSS
from ui.window import MainWindow

def main() -> None:
    app = QApplication(sys.argv)
    app.setStyleSheet(DARK_QSS)

    w = MainWindow()
    w.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
