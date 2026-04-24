class Summoner:
    def __init__(self, data):
        self.name = data.get("name")
        self.level = data.get("summonerLevel")