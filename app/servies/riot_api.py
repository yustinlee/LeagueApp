import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RIOT_API_KEY")

def get_summoner(name, region="na1"):
    url = f"https://{region}.api.riotgames.com/lol/summoner/v4/summoners/by-name/{name}"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    return response.json()