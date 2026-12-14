# The Half-Life of Hype: Seven Years of My PlayStation Habits

**DSA 210 – Introduction to Data Science · Sabancı University · Fall 2026**<br>
Individual course project by Berkay Şimşek

> Every autumn a new FIFA / EA SPORTS FC comes out, I play it a lot, and then interest fades. **How fast does that hype fade?** And how much did big life changes (the pandemic, the university entrance exam, moving into a dorm without my console) reshape my gaming?

Data: my own daily PlayStation log, **June 2019 – November 2026**: 1,540 hours, 1,097 game-days, 21 games.

---

## Key findings

**1. Every FIFA / FC has the same half-life: about 3 months.**
For four different editions, released in four different years, I played half of all the hours I would ever spend on the game within **90–100 days** of starting it. If the weeks of a season were in random order, the half-life would be 22–26 weeks; the real one is 12–14 weeks every time (permutation test, p ≤ 0.012 for each edition).

![Cumulative share of play time per edition](figures/fifa_cumulative_share.png)

**2. Hype is a season, not a spike.** I play 2.2–2.8× more per day in the first 90 days than in the rest of the season. Play time does not collapse right after release: there is a plateau of 3–5 months, then a fade in spring. How *strong* the start is changes from year to year (FC 24 started strongest), but the *shape* stays the same.

**3. Life decides how much I play. Choice beats access.**

![Weekly play time with life phases](figures/weekly_timeseries.png)

| Phase | Hours per week | Days I played |
|---|---|---|
| COVID-19 lockdown (2020) | **10.1** | 84% |
| Before the pandemic | 4.0 | 34% |
| Grade 11, exam prep starts | 2.0 | 37% |
| **Grade 12 / YKS year** (console at home) | **0.0** | **0%** |
| **Prep year, fall, dorm** (no console) | 0.5 | 6% |
| Prep year, spring, after the Feb 2023 earthquakes (hybrid teaching, partly home) | 4.4 | 31% |
| University, own flat (since Sep 2023) | 5.6 | 45% |

- In my YKS year the console was at home, and I still did not play for a single week. That is a *choice*.
- In the dorm I had *no access*, but I still played a little during visits home, so it is slightly higher than the YKS year.
- When teaching moved partly online after the earthquakes and I was home more, play came back immediately (6% → 31% of days).

**4. Weekends are longer, not more frequent.** At university I play on weekend days somewhat more often, but above all weekend days are **1.8× longer** (1.17 h vs 0.65 h per day).

---

## Data

| Source | Content |
|---|---|
| **Sony Data Access Request – "Gameplay Online" sheet** | Play time and number of online sessions per game per day, Jun 2019 – Nov 2026. Requested via PlayStation Account Management → Privacy Settings → Data Access Request. |
| Life-phase calendar | My own timeline: school years, YKS date (18–19 June 2022), dorm period, the 6 February 2023 earthquakes, move to my own flat. |

**Privacy.** The Sony export also contains account, device, wallet and transaction sheets. Only the gameplay sheet is read; the raw export is never committed (`.gitignore` blocks `*.xlsx` and `*.zip`).

**Life phases used in the analysis**

| Phase | Period |
|---|---|
| Pre-pandemic | 27 Jun 2019 – 10 Mar 2020 |
| Lockdown | 11 Mar – 31 Jul 2020 |
| Grade 11 | Aug 2020 – Jun 2021 |
| Grade 12 / YKS | Jul 2021 – 19 Jun 2022 |
| Post-exam summer | 20 Jun – 18 Sep 2022 |
| Prep fall (dorm) | 19 Sep 2022 – 5 Feb 2023 |
| Prep spring (hybrid) | 6 Feb – 30 Jun 2023 |
| Summer 2023 | Jul – Aug 2023 |
| University (own flat) | Sep 2023 – Nov 2026 |

## Methods

1. **Cleaning** (`src/clean_sony_export.py`): read the gameplay sheet, convert seconds to hours, and add the days with no play as zeros, so every calendar day exists (`data/processed/daily_calendar.csv`).
2. **Exploratory analysis** ([`notebooks/01_eda.ipynb`](notebooks/01_eda.ipynb)): weekly time series, phase averages, season curves for each FIFA/FC edition aligned at the first day I played it, weekday profile, game mix by year.
3. **Half-life:** for each edition, the number of days until 50% of its total play time was reached.
4. **Hypothesis tests** ([`notebooks/02_hypothesis_tests.ipynb`](notebooks/02_hypothesis_tests.ipynb)), α = 0.05, with Bonferroni correction where several related tests are run. Play time is heavily skewed (many zero weeks), so rank-based tests are used instead of t-tests and ANOVA.

| Question | H₀ | Test | Result |
|---|---|---|---|
| Does weekly play time differ across life phases? | Same distribution in every phase | Kruskal–Wallis + 5 planned Mann–Whitney U pairs | **Rejected** (p < 10⁻²³) |
| Does *whether* I play depend on the phase? | Playing is independent of phase | Chi-square test of independence | **Rejected** (p < 10⁻⁹⁰) |
| Dorm fall vs hybrid spring: share of days played | Same share | Fisher's exact test | **Rejected** (p ≈ 10⁻⁸) |
| Are play days spread evenly over the week? | Uniform over weekdays | Chi-square goodness-of-fit | Rejected, but only just (p = 0.048) |
| Are weekend days longer? | Not longer than weekdays | One-sided Mann–Whitney U | **Rejected** (p ≈ 10⁻⁸) |
| Are the first 90 days of an edition more intense? | Not higher than the rest of the season | One-sided Mann–Whitney U, per edition | **Rejected** for all 4 editions |
| Is the ~3-month half-life just chance? | Week order within a season is random | Permutation test (10,000 shuffles), per edition | **Rejected** for all 4 editions |
| Is the early hype equally strong every year? | Same first-90-day distribution for all editions | Kruskal–Wallis | **Rejected** (p = 0.001) |

Not significant after correction: hybrid spring vs dorm fall in *weekly hours* (most weeks are zero in both), and university vs pre-pandemic.

## Limitations

- **Online play only.** The Sony sheet records online sessions. Offline single-player games (e.g. God of War) and Fortnite are missing, so totals understate my real play time (Sony's 2025 Wrap-Up shows 667 h vs 326 h here). FIFA/FC and Call of Duty, the main games here, are played online, so the trends are reliable; absolute totals are not.
- **Four editions.** The half-life result rests on four seasons; FIFA 21–23 fall into the exam and dorm years and have too little play.
- **Weeks are not independent.** Habits carry over from one week to the next, so p-values are best read as strong indications, not exact probabilities.
- **Phase boundaries are approximate** and come from my own memory.

## Reproduce

```bash
pip install -r requirements.txt
python src/clean_sony_export.py path/to/your/DataReport.xlsx   # → data/processed/gameplay_daily.csv
jupyter notebook notebooks/                                     # run 01_eda, then 02_hypothesis_tests
```

`src/collect_psn_data.py` (optional) pulls trophy history through the PlayStation Network API with [PSNAWP](https://pypi.org/project/PSNAWP/); it needs an `NPSSO` token in a local `.env` file (see `.env.example`).

## Repository structure

```
├── data/processed/    # gameplay_daily.csv (cleaned Sony data), daily_calendar.csv (every day + phase)
├── notebooks/         # 01_eda.ipynb, 02_hypothesis_tests.ipynb
├── figures/           # all charts used above
├── src/               # clean_sony_export.py, collect_psn_data.py
└── requirements.txt
```

## More figures

| | |
|---|---|
| ![Monthly play time per season](figures/fifa_monthly_seasons.png) | ![Half-life permutation test](figures/half_life_permutation.png) |
| ![Weekly hours by phase](figures/phases_hours_per_week.png) | ![Weekday profile](figures/weekday_profile.png) |
| ![Game mix by year](figures/game_family_by_year.png) | |
