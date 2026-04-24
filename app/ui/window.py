from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QGraphicsOpacityEffect
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve

from app.ui.widgets.search_bar import SearchBar
from app.workers.search_worker import SearchWorker


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gaming Accounts")
        self.resize(700, 500)

        self.worker = None

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(15)

        icon = QLabel("🎮")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon.setStyleSheet("font-size: 42px;")

        title = QLabel("Gaming Accounts")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold;")

        subtitle = QLabel("Search and discover gaming profiles")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #888888; font-size: 14px;")

        self.search = SearchBar()
        self.search.searchSubmitted.connect(self.handle_search)

        # 🔥 Modern result card (instead of plain label)
        self.result_label = QLabel("")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setStyleSheet("""
            QLabel {
                background-color: #1a1a1a;
                border: 1px solid #2a2a2a;
                border-radius: 12px;
                padding: 20px;
                font-size: 16px;
            }
        """)
        self.result_label.setFixedWidth(350)

        # 🔥 Opacity effect for fade animation
        self.opacity_effect = QGraphicsOpacityEffect()
        self.result_label.setGraphicsEffect(self.opacity_effect)
        self.opacity_effect.setOpacity(0)

        layout.addWidget(icon)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(self.search, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addSpacing(30)
        layout.addWidget(self.result_label, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

    def handle_search(self, query: str):
        if self.worker and self.worker.isRunning():
            return

        # 🔥 Split Riot ID
        if "#" not in query:
            self.result_label.setText("❌ Use format: Name#Tag")
            return

        gameName, tagLine = query.split("#", 1)

        self.search.setDisabled(True)
        self.result_label.setText("Searching...")

        self.fade(1, 0)

        self.worker = SearchWorker(gameName.strip(), tagLine.strip())

        self.worker.resultReady.connect(self.display_result)
        self.worker.errorOccurred.connect(self.display_error)
        self.worker.finished.connect(self.on_finished)

        self.worker.start()

    def display_result(self, data: dict):
        text = (
            f"<b>{data['gameName']}#{data['tagLine']}</b><br><br>"
            f"PUUID: {data['puuid'][:20]}..."
        )

        self.result_label.setText(text)
        self.fade(0, 1)
        
    def display_error(self, error: str):
        self.result_label.setText(f"❌ {error}")
        self.fade(0, 1)

    def on_finished(self):
        self.search.setDisabled(False)

    # 🔥 Animation helper
    def fade(self, start, end):
        self.anim = QPropertyAnimation(self.opacity_effect, b"opacity")
        self.anim.setDuration(300)
        self.anim.setStartValue(start)
        self.anim.setEndValue(end)
        self.anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.anim.start()