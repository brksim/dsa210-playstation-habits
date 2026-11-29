"""Collect my PlayStation trophy history and play-time stats.

Run from the repository root:
    python src/collect_psn_data.py

Needs a .env file in the repository root containing:
    NPSSO=<your 64-character npsso code>
The .env file is listed in .gitignore and must never be committed.

Outputs (data/raw/):
    games.csv      one row per game: trophy progress and counts
    trophies.csv   one row per EARNED trophy, with the time it was earned
    play_time.csv  one row per PS4/PS5 game: play count, play time, first/last played
"""
import enum
import os
import time
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from psnawp_api import PSNAWP

OUT_DIR = Path("data/raw")
LOCAL_TZ = "Europe/Istanbul"
PAUSE_SECONDS = 1.5  # be gentle with the API: the library warns that heavy use can get an account banned


def plain(value):
    """Turn enums, datetimes and timedeltas into CSV-friendly values."""
    if isinstance(value, enum.Enum):
        return value.name
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, timedelta):
        return round(value.total_seconds() / 3600, 2)  # hours
    if isinstance(value, (set, frozenset, list, tuple)):
        return ", ".join(str(plain(v)) for v in value)
    return value


def get(obj, *names):
    """Return the first attribute that exists (attribute names differ slightly between library versions)."""
    for name in names:
        if hasattr(obj, name):
            return plain(getattr(obj, name))
    return None


def to_local(series):
    """UTC ISO strings -> Istanbul local time."""
    return pd.to_datetime(series, utc=True, errors="coerce").dt.tz_convert(LOCAL_TZ)


def main():
    load_dotenv()
    npsso = os.getenv("NPSSO")
    if not npsso:
        raise SystemExit("NPSSO not found. Create a .env file with NPSSO=<your code>.")

    client = PSNAWP(npsso).me()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1) Games with trophy summaries
    titles = list(client.trophy_titles())
    print(f"Found {len(titles)} games with trophies.")
    game_rows, trophy_rows = [], []

    for i, title in enumerate(titles, 1):
        name = get(title, "title_name", "name")
        np_id = get(title, "np_communication_id")
        platforms = getattr(title, "title_platform", None) or []
        platform = next(iter(platforms), None) if not isinstance(platforms, str) else platforms
        earned = getattr(title, "earned_trophies", None)
        game_rows.append({
            "game": name,
            "np_communication_id": np_id,
            "platform": plain(platform),
            "progress_pct": get(title, "progress"),
            "bronze": getattr(earned, "bronze", None),
            "silver": getattr(earned, "silver", None),
            "gold": getattr(earned, "gold", None),
            "platinum": getattr(earned, "platinum", None),
            "last_trophy_utc": get(title, "last_updated_datetime", "last_updated_date_time"),
        })

        # 2) Every earned trophy of this game, with its timestamp
        print(f"[{i}/{len(titles)}] {name}")
        try:
            trophies = client.trophies(np_id, platform, include_progress=True, trophy_group_id="all")
            for t in trophies:
                if not getattr(t, "earned", False):
                    continue
                trophy_rows.append({
                    "game": name,
                    "platform": plain(platform),
                    "trophy_id": get(t, "trophy_id"),
                    "trophy_name": get(t, "trophy_name"),
                    "trophy_type": get(t, "trophy_type"),
                    "trophy_group_id": get(t, "trophy_group_id"),
                    "rarity": get(t, "trophy_rarity"),
                    "earn_rate_pct": get(t, "trophy_earn_rate"),
                    "earned_utc": get(t, "earned_date_time"),
                })
        except Exception as e:  # one failing game should not stop the whole run
            print(f"   skipped: {e}")
        time.sleep(PAUSE_SECONDS)

    games = pd.DataFrame(game_rows)
    trophies = pd.DataFrame(trophy_rows)
    if not trophies.empty:
        trophies["earned_local"] = to_local(trophies["earned_utc"])
        trophies = trophies.sort_values("earned_local")
    games.to_csv(OUT_DIR / "games.csv", index=False)
    trophies.to_csv(OUT_DIR / "trophies.csv", index=False)

    # 3) Play time per game (PS4/PS5 only)
    stat_rows = []
    try:
        for s in client.title_stats():
            stat_rows.append({
                "game": get(s, "name"),
                "title_id": get(s, "title_id"),
                "category": get(s, "category"),
                "play_count": get(s, "play_count"),
                "play_hours": get(s, "play_duration"),
                "first_played_utc": get(s, "first_played_date_time"),
                "last_played_utc": get(s, "last_played_date_time"),
            })
    except Exception as e:
        print(f"Play-time stats skipped: {e}")
    pd.DataFrame(stat_rows).to_csv(OUT_DIR / "play_time.csv", index=False)

    print(f"\nSaved {len(games)} games, {len(trophies)} earned trophies, {len(stat_rows)} play-time rows to {OUT_DIR}/")


if __name__ == "__main__":
    main()
