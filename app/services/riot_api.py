import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RIOT_API_KEY")

BASE_URL = "https://{region}.api.riotgames.com"


class RiotAPIError(Exception):
    pass


def get_summoner(name: str, region: str = "na1") -> dict:
    if not API_KEY:
        raise RiotAPIError("Missing RIOT_API_KEY in .env")

    url = f"{BASE_URL.format(region=region)}/lol/summoner/v4/summoners/by-name/{name}"
    headers = {"X-Riot-Token": API_KEY}

    try:
        response = requests.get(url, headers=headers, timeout=5)
    except requests.RequestException as e:
        raise RiotAPIError(f"Network error: {e}")

    if response.status_code == 200:
        data = response.json()

        return {
            "name": data.get("name"),
            "level": data.get("summonerLevel"),
            "id": data.get("id"),
            "puuid": data.get("puuid"),
        }

    elif response.status_code == 404:
        raise RiotAPIError("Summoner not found")

    elif response.status_code == 403:
        raise RiotAPIError("Invalid API key")

    elif response.status_code == 429:
        raise RiotAPIError("Rate limit exceeded")

    else:
        raise RiotAPIError(f"Unexpected error: {response.status_code}")