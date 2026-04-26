import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("RIOT_API_KEY")

BASE_URL = "https://{region}.api.riotgames.com"


class RiotAPIError(Exception):
    pass


# 🔥 SIMPLE RATE LIMITER
LAST_REQUEST_TIME = 0


def rate_limited_request():
    global LAST_REQUEST_TIME

    now = time.time()
    elapsed = now - LAST_REQUEST_TIME

    if elapsed < 0.06:  # ~16 req/sec safe buffer
        time.sleep(0.06 - elapsed)

    LAST_REQUEST_TIME = time.time()


# 🔥 SAFE REQUEST WITH RETRY
def safe_request(url, headers):
    for _ in range(3):
        rate_limited_request()
        response = requests.get(url, headers=headers, timeout=5)

        if response.status_code == 200:
            return response

        if response.status_code == 429:
            print("Rate limited → waiting...")
            time.sleep(1.2)
            continue

        return response

    raise RiotAPIError("Too many retries (rate limit)")


# 🔥 ACCOUNT BY RIOT ID
def get_account(gameName: str, tagLine: str, region: str = "americas") -> dict:
    url = f"{BASE_URL.format(region=region)}/riot/account/v1/accounts/by-riot-id/{gameName}/{tagLine}"
    headers = {"X-Riot-Token": API_KEY}

    response = safe_request(url, headers)

    if response.status_code == 200:
        data = response.json()
        return {
            "gameName": data.get("gameName"),
            "tagLine": data.get("tagLine"),
            "puuid": data.get("puuid"),
        }

    raise RiotAPIError(f"Account fetch failed: {response.status_code}")


# 🔥 ACCOUNT BY PUUID (USED ONLY IF MISSING)
def get_account_by_puuid(puuid: str, region: str = "americas") -> dict:
    url = f"{BASE_URL.format(region=region)}/riot/account/v1/accounts/by-puuid/{puuid}"
    headers = {"X-Riot-Token": API_KEY}

    response = safe_request(url, headers)

    if response.status_code == 200:
        data = response.json()
        return {
            "gameName": data.get("gameName"),
            "tagLine": data.get("tagLine"),
            "puuid": data.get("puuid"),
        }

    return None


# 🔥 MATCH IDS (LAST 50)
def get_match_ids(puuid: str, start: int = 0, count: int = 50):
    url = f"{BASE_URL.format(region='americas')}/lol/match/v5/matches/by-puuid/{puuid}/ids?start={start}&count={count}"
    headers = {"X-Riot-Token": API_KEY}

    response = safe_request(url, headers)

    if response.status_code == 200:
        return response.json()

    raise RiotAPIError(f"Match ID fetch failed: {response.status_code}")


# 🔥 MATCH DETAILS
def get_match_details(match_id: str):
    url = f"{BASE_URL.format(region='americas')}/lol/match/v5/matches/{match_id}"
    headers = {"X-Riot-Token": API_KEY}

    response = safe_request(url, headers)

    if response.status_code == 200:
        return response.json()

    raise RiotAPIError(f"Match fetch failed: {response.status_code}")