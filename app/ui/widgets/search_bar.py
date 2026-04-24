from PyQt6.QtWidgets import QLineEdit
from PyQt6.QtCore import pyqtSignal


class SearchBar(QLineEdit):
    searchSubmitted = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.setPlaceholderText("Search by username or platform...")
        self.setFixedWidth(400)
        self.setFixedHeight(40)

        # Trigger search when Enter is pressed
        self.returnPressed.connect(self.emit_search)

    def emit_search(self):
        text = self.text().strip()
        if text:
            self.searchSubmitted.emit(text)