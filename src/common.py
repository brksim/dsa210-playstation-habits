"""Shared helpers for the notebooks: loading, naming, life phases, FIFA/FC seasons, chart style."""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
FIG = ROOT / "figures"

FIRST_DAY, LAST_DAY = "2019-06-27", "2026-11-10"   # first and last day in the Sony export

# ---------------------------------------------------------------- names
def short_name(game: str) -> str:
    """Short, consistent game names (the export uses several spellings and ™/® marks)."""
    g = game.replace("™", "").replace("®", "")
    for ed in ("FC 24", "FC 25", "FC 26"):
        if ed in g:
            return ed
    if g.startswith("FIFA"):
        return g
    if "Modern Warfare" in g:
        return "CoD: Modern Warfare"
    if g == "Call of Duty":
        return "CoD (2023+ hub)"
    return g


def family(name: str) -> str:
    if name.startswith(("FIFA", "FC ")):
        return "FIFA / FC"
    if name.startswith("CoD") or "CALL OF DUTY" in name.upper():
        return "Call of Duty"
    return "Other"


def load_raw() -> pd.DataFrame:
    """One row per game per day with recorded play."""
    raw = pd.read_csv(DATA / "gameplay_daily.csv", parse_dates=["date"])
    raw["name"] = raw.game.map(short_name)
    raw["family"] = raw.name.map(family)
    return raw

# ---------------------------------------------------------------- life phases
PHASES = [
    ("Pre-pandemic",          "2019-06-27", "2020-03-10"),
    ("Lockdown",              "2020-03-11", "2020-07-31"),
    ("Grade 11",              "2020-08-01", "2021-06-30"),
    ("Grade 12 / YKS",        "2021-07-01", "2022-06-19"),
    ("Post-exam summer",      "2022-06-20", "2022-09-18"),
    ("Prep fall (dorm)",      "2022-09-19", "2023-02-05"),
    ("Prep spring (hybrid)",  "2023-02-06", "2023-06-30"),
    ("Summer 2023",           "2023-07-01", "2023-08-31"),
    ("University (own flat)", "2023-09-01", LAST_DAY),
]
PHASE_ORDER = [p[0] for p in PHASES]


def build_daily(raw: pd.DataFrame) -> pd.DataFrame:
    """Every calendar day (zero on days with no recorded play), labelled with its life phase."""
    daily = (raw.groupby("date").agg(hours=("hours", "sum"), sessions=("sessions", "sum"))
                .reindex(pd.date_range(FIRST_DAY, LAST_DAY, freq="D"), fill_value=0)
                .rename_axis("date").reset_index())
    edges = [pd.Timestamp(PHASES[0][1]) - pd.Timedelta(days=1)] + [pd.Timestamp(e) for _, _, e in PHASES]
    daily["phase"] = pd.cut(daily.date, bins=edges, labels=PHASE_ORDER)
    daily["played"] = daily.hours > 0
    daily["weekday"] = daily.date.dt.day_name()
    daily["weekend"] = daily.date.dt.dayofweek >= 5
    return daily

# ---------------------------------------------------------------- FIFA / FC seasons
MAIN_EDITIONS = ["FIFA 20", "FC 24", "FC 25", "FC 26"]
ALL_EDITIONS = ["FIFA 19", "FIFA 20", "FIFA 21", "FIFA 22", "FIFA 23", "FC 24", "FC 25", "FC 26"]
SEASON_DAYS = 365   # fixed observation window from the first day I played an edition


def build_seasons(raw: pd.DataFrame, editions=MAIN_EDITIONS, days=SEASON_DAYS) -> dict:
    """For each edition: daily recorded hours over a fixed window starting on the first day I played it.

    Days without play are zeros. An edition is skipped if its window runs past the end of the data
    or if it was already being played on the first day of the export (start unknown).
    """
    seasons = {}
    for ed in editions:
        e = raw[raw.name == ed].groupby("date").hours.sum()
        if e.empty:
            continue
        start = e.index.min()
        end = start + pd.Timedelta(days=days - 1)
        if end > pd.Timestamp(LAST_DAY) or start <= pd.Timestamp(FIRST_DAY):
            continue
        seasons[ed] = e.reindex(pd.date_range(start, end), fill_value=0)
    return seasons


def t_milestone(season: pd.Series, q: float) -> int:
    """T_q: days from the first play day until q (e.g. 0.5) of the window's recorded hours are reached.
    Day 0 is the first play day, so T50 = 93 means the 50% mark is reached on the 94th day."""
    cum = season.cumsum().values / season.sum()
    return int(np.argmax(cum >= q - 1e-12))

# ---------------------------------------------------------------- chart style
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, INK2, GRID, BAND = "#191919", "#666666", "#e6e6e6", "#f3f3f3"
EDITION_COLORS = dict(zip(MAIN_EDITIONS, [BLUE, ORANGE, AQUA, YELLOW]))


def set_style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 150, "font.size": 10,
        "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2,
    })
    FIG.mkdir(exist_ok=True)
