"""Clean the "Gameplay Online" sheet of a Sony Data Access Request export.

The Sony export is an Excel workbook with many sheets (account, device, wallet,
transactions, ...). Only the gameplay sheet is read here; nothing else is kept.

Usage:
    python src/clean_sony_export.py path/to/DataReport.xlsx

Output:
    data/processed/gameplay_daily.csv  with columns
    game, date, hours, sessions   (one row per game per day played)
"""
import sys
from pathlib import Path

import openpyxl
import pandas as pd

HEADER_ROW = 3          # 0-based row index of 'Name | Date Of Play | Session Duration | Total Session'
OUT = Path(__file__).resolve().parents[1] / "data" / "processed" / "gameplay_daily.csv"


def load_gameplay(xlsx_path: str) -> pd.DataFrame:
    wb = openpyxl.load_workbook(xlsx_path, read_only=True)
    # Sheet titles contain literal quote characters, so match by substring.
    ws = next(w for w in wb.worksheets if "Gameplay" in w.title)
    rows = list(ws.iter_rows(values_only=True))
    data = [r[:4] for r in rows[HEADER_ROW + 1:] if r and r[0]]

    df = pd.DataFrame(data, columns=["game", "date", "seconds", "sessions"])
    df["date"] = pd.to_datetime(df["date"])
    df["seconds"] = pd.to_numeric(df["seconds"])
    df["sessions"] = pd.to_numeric(df["sessions"])
    df["hours"] = (df["seconds"] / 3600).round(3)
    return df[["game", "date", "hours", "sessions"]].sort_values(["date", "game"], ascending=[False, True])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    df = load_gameplay(sys.argv[1])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"{len(df)} rows, {df.game.nunique()} games, "
          f"{df.date.min().date()} to {df.date.max().date()}, {df.hours.sum():.0f} hours → {OUT}")
