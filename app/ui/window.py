from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt
from app.ui.widgets.search_bar import SearchBar


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gaming Accounts")
        self.resize(700, 500)

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(15)

        # 🎮 Icon
        icon = QLabel("🎮")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setStyleSheet("font-size: 42px;")

        # Title
        title = QLabel("Gaming Accounts")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        # Subtitle
        subtitle = QLabel("Search and discover gaming profiles")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #aaaaaa; font-size: 14px;")

        # Search bar
        self.search = SearchBar()
        self.search.searchSubmitted.connect(self.handle_search)

        # Result label (NEW)
        self.result_label = QLabel("Results will appear here")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("color: #cccccc; font-size: 16px;")

        layout.addWidget(icon)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(self.search, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addSpacing(20)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def handle_search(self, query: str):
        # For now, just display the query
        # Later this will call your API
        self.result_label.setText(f"Searching for: {query}")