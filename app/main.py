import sys
from PyQt6.QtWidgets import QApplication
from app.ui.window import MainWindow
from app.ui.styles import STYLE

def main():
    app = QApplication(sys.argv)

    app.setStyleSheet(STYLE)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()