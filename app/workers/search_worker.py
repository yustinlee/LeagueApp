from PyQt6.QtCore import QThread, pyqtSignal

from app.services.riot_api import (
    get_account,
    get_match_ids,
    get_match_details,
    get_account_by_puuid
)

from app.services.database import (
    save_player,
    save_match,
    match_exists,
    player_exists
)


class SearchWorker(QThread):
    resultReady = pyqtSignal(dict)
    errorOccurred = pyqtSignal(str)

    def __init__(self, gameName: str, tagLine: str):
        super().__init__()
        self.gameName = gameName
        self.tagLine = tagLine

    def run(self):
        try:
            account = get_account(self.gameName, self.tagLine)
            save_player(account)

            puuid = account["puuid"]

            match_ids = get_match_ids(puuid, count=50)

            for match_id in match_ids:

                if match_exists(match_id):
                    continue

                print(f"Fetching new match: {match_id}")

                match_data = get_match_details(match_id)
                save_match(match_data, puuid)

                # 🔥 ONLY fetch missing players (huge optimization)
                for p in match_data["info"]["participants"]:
                    puuid_other = p["puuid"]

                    if not player_exists(puuid_other):
                        try:
                            acc = get_account_by_puuid(puuid_other)
                            if acc:
                                save_player(acc)
                        except Exception:
                            pass

            self.resultReady.emit(account)

        except Exception as e:
            self.errorOccurred.emit(str(e))