from PyQt6.QtCore import QThread, pyqtSignal
from app.services.riot_api import get_account
from app.services.database import get_player, save_player


class SearchWorker(QThread):
    resultReady = pyqtSignal(dict)
    errorOccurred = pyqtSignal(str)

    def __init__(self, gameName: str, tagLine: str):
        super().__init__()
        self.gameName = gameName
        self.tagLine = tagLine

    def run(self):
        try:
            cached = get_player(self.gameName, self.tagLine)
            if cached:
                self.resultReady.emit(cached)
                return

            data = get_account(self.gameName, self.tagLine)
            save_player(data)

            self.resultReady.emit(data)

        except Exception as e:
            self.errorOccurred.emit(str(e))