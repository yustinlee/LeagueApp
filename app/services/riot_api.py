import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RIOT_API_KEY")

if API_KEY:
    API_KEY = API_KEY.strip()

BASE_URL = "https://{region}.api.riotgames.com"


class RiotAPIError(Exception):
    pass


def get_account(gameName: str, tagLine: str, region: str = "americas") -> dict:
    if not API_KEY:
        raise RiotAPIError("Missing RIOT_API_KEY in .env")

    url = f"{BASE_URL.format(region=region)}/riot/account/v1/accounts/by-riot-id/{gameName}/{tagLine}"
    headers = {"X-Riot-Token": API_KEY}

    try:
        response = requests.get(url, headers=headers, timeout=5)
    except requests.RequestException as e:
        raise RiotAPIError(f"Network error: {e}")

    if response.status_code == 200:
        data = response.json()
        return {
            "gameName": data.get("gameName"),
            "tagLine": data.get("tagLine"),
            "puuid": data.get("puuid"),
        }

    elif response.status_code == 404:
        raise RiotAPIError("Account not found")

    elif response.status_code == 403:
        raise RiotAPIError("Invalid API key or wrong region")

    elif response.status_code == 429:
        raise RiotAPIError("Rate limit exceeded")

    else:
        raise RiotAPIError(f"Unexpected error: {response.status_code}")