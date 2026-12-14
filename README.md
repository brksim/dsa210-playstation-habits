# The Half-Life of Hype: Seven Years of My PlayStation Habits

**DSA 210 – Introduction to Data Science · Sabancı University · Fall 2026**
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

| Source | What it contains | How it is collected |
|---|---|---|
| **Sony Data Access Request – "Gameplay Online" (main dataset)** | Daily play time and online session count per game, June 2019 – November 2026: 1,097 game-days, 21 games, ~1,540 hours | PlayStation Account Management → Privacy Settings → Data Access Request → cleaned into `data/processed/gameplay_daily.csv` |
| PlayStation trophy history | Trophies with exact timestamps, including offline story games | PlayStation Network API via [PSNAWP](https://pypi.org/project/PSNAWP/) (`src/collect_psn_data.py`) |
| Game release dates | Official release date of each FIFA / FC edition | Public sources (EA, Wikipedia) |
| Life-phase calendar | Dates of the phases listed below | Self-reported |
| Istanbul daily weather *(optional)* | Precipitation and temperature per day | [Open-Meteo](https://open-meteo.com/) historical API |

Only the gameplay sheet of the Sony export is used. Account, device, wallet and transaction sheets are excluded and never committed. Access tokens live in a local `.env` file that is git-ignored.

**Known limitation:** the Sony sheet records *online* play only. Offline single-player games (e.g. God of War) and Fortnite are missing, so totals understate my real play time (Sony's 2025 Wrap-Up reports 667 h vs 326 h here). The analysis therefore focuses on *changes over time* within online play, mainly FIFA/FC and Call of Duty, which are online-first games. Trophy timestamps are used as a cross-check for offline play.

### Life phases

| Phase | Approx. period | Situation |
|---|---|---|
| A. High school / lockdown | Jun 2019 – Jun 2020 | Regular play, COVID-19 lockdown from March 2020 |
| B. Final high-school years | Jul 2020 – Jun 2021 | School load increases |
| C. YKS year | Jul 2021 – Jun 2022 | University entrance exam preparation (exam in June 2022) |
| D1. Prep year, fall | Sep 2022 – Feb 2023 | Sabancı prep year, living in a dorm, console left at home |
| D2. Prep year, spring | Feb – Jun 2023 | After the 6 February 2023 earthquakes teaching was partly online, so I was partly at home with the console |
| E. University, own flat | Sep 2023 – now | Console available again |

*(Exact boundaries are finalised during data cleaning.)*

## Research questions and hypotheses

**RQ1 – Hype decay (main question).** After I start a new FIFA/FC edition, how quickly does my play time decline?
- Model weekly play time after the first play day as an exponential decay, and estimate each edition's **half-life**.
- *H₀:* weekly play time in the first 4 weeks equals play time in weeks 5–12 (Mann–Whitney U / Welch t-test).
- *H₀:* the decay rate is the same for every edition (compare FIFA 20, FC 24, FC 25 and FC 26). First EDA result: every edition reaches 50% of its total play time after 90–100 days.
- Does a new edition immediately replace the old one (cannibalisation around release day)?

**RQ2 – Life phases.** How much did each life phase change my gaming?
- *H₀:* mean weekly play time is equal across phases (Kruskal–Wallis, then pairwise tests with Bonferroni correction).
- *H₀:* the share of days I play at all is the same across phases (chi-square test of independence).
- Phases C and D form a natural experiment: low play in D1 reflects **no access** to the console, phase C reflects **choice** (the console was at home), and D2 shows what happens when access returns (0.5 → 4.4 hours per week).

**RQ3 – Weekly rhythm.** *H₀:* play time is spread evenly across the days of the week (chi-square goodness-of-fit). First look: weekend days average ~1.9 h vs ~1.4 h on weekdays.

**RQ4 – Weather *(optional)*.** *H₀:* play time is the same on rainy and dry days.

## Planned methods

- **Cleaning:** parse the Sony sheet, convert durations from seconds to hours, fill non-play days with zero, label each day with its phase and edition.
- **EDA:** weekly time series with phases shaded, overlaid hype curves aligned at day 0, weekday profile, game-share plot over time.
- **Modelling and tests:** exponential decay fit (`scipy.optimize.curve_fit`), Mann–Whitney U, Kruskal–Wallis, chi-square tests, Bonferroni correction.
- **Presentation:** interactive Plotly charts published through GitHub Pages, plus a written summary in this README.

## Repository structure

```
├── data/
│   ├── raw/          # trophy data from PSNAWP (Sony export is never committed)
│   └── processed/    # cleaned tables used in the analysis
├── notebooks/        # EDA and analysis notebooks
├── src/              # collection and cleaning scripts
├── figures/          # exported charts
└── README.md
```

## Timeline

| Dates | Work |
|---|---|
| by 30 Nov | Repository setup, Sony data export, clean daily dataset |
| 1–2 Dec | Release dates, life-phase calendar, trophy data |
| 8–20 Dec | Exploratory analysis, hype curves |
| 21 Dec – 3 Jan | Decay models, hypothesis tests, Plotly visualisations |
| 4–10 Jan | Final README / presentation, make repository public |

## Status

🟡 Exploratory analysis (`notebooks/01_eda.ipynb`) and hypothesis tests (`notebooks/02_hypothesis_tests.ipynb`) done; interactive Plotly presentation next.
