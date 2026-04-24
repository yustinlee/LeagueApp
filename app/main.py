import sys
from PyQt6.QtWidgets import QApplication
from app.ui.window import MainWindow
from app.ui.styles import STYLE

app = QApplication(sys.argv)

app.setStyleSheet(STYLE)

window = MainWindow()
window.show()

app.exec()