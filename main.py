import sys
from PyQt6.QtWidgets import QApplication
from window import MainWindow
from styles import STYLE

app = QApplication(sys.argv)

app.setStyleSheet(STYLE)

window = MainWindow()
window.show()

app.exec()