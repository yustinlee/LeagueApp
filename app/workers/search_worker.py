from PyQt6.QtCore import QThread, pyqtSignal
from app.services.riot_api import get_account


class SearchWorker(QThread):
    resultReady = pyqtSignal(dict)
    errorOccurred = pyqtSignal(str)

    def __init__(self, gameName: str, tagLine: str):
        super().__init__()
        self.gameName = gameName
        self.tagLine = tagLine

    def run(self):
        try:
            data = get_account(self.gameName, self.tagLine)
            self.resultReady.emit(data)
        except Exception as e:
            self.errorOccurred.emit(str(e))