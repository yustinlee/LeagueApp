from PyQt6.QtWidgets import QLineEdit
from PyQt6.QtCore import pyqtSignal


class SearchBar(QLineEdit):
    searchSubmitted = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.setPlaceholderText("Enter Riot ID (Name#Tag)...")
        self.setFixedWidth(400)
        self.setFixedHeight(40)

        self.returnPressed.connect(self.emit_search)

    def emit_search(self):
        text = self.text().strip()
        if text:
            self.searchSubmitted.emit(text)