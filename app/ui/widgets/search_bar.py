from PyQt6.QtWidgets import QLineEdit

class SearchBar(QLineEdit):
    def __init__(self):
        super().__init__()

        self.setPlaceholderText("Search by username or platform...")
        self.setFixedWidth(400)
        self.setFixedHeight(40)