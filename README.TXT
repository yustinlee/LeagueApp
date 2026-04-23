# League Tracker: Who Plays With Who

## Overview
This application is a League of Legends tracking tool designed to analyze match history and identify which players frequently play together. It helps visualize connections between players, duo patterns, and team interactions over time.

This is NOT a Riot-affiliated product and uses public match data APIs.

---

## Features
- Track player match history
- Detect frequent teammates (duos / squads)
- Analyze win rates with specific players
- View interaction history between summoners
- Simple API backend for data retrieval

---

## How It Works
The app uses a backend API to fetch match data and processes relationships between players based on:
- Shared matches
- Team participation
- Match frequency
- Win/loss outcomes

The processed data is returned to the frontend for visualization.

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/league-tracker.git
cd league-tracker