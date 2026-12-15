# The Half-Life of Hype 🎮

### Seven years of my PlayStation data. A remarkably consistent halfway point. A very different second half.

**DSA 210 – Introduction to Data Science · Sabancı University · Fall 2026**<br>
Individual course project by Berkay Şimşek

Every autumn a new FIFA / EA SPORTS FC comes out. I play it a lot for a while, and eventually move on. **How predictable is that cycle?** And how much did big life events (the pandemic, the university entrance exam, a dorm year without my console) change how much I play?

I requested my personal gameplay history from Sony to find out.

| **1,537** | **2,694** | **965** | **21** |
|:---:|:---:|:---:|:---:|
| recorded hours | calendar days (Jun 2019 – Nov 2026) | days with play | games |

*All figures refer to gameplay recorded in Sony's "Gameplay Online" export, which contains about 49% of the hours shown in my 2025 PlayStation Wrap-Up – see [Data and its limits](#data-and-its-limits).*

---

## 1. The 95-day milestone

For each FIFA / FC edition I start the clock on the first day I played it and follow it for 365 days. **T50** (my "half-life") is the number of days until I had played half of that season's recorded hours.

| | FIFA 20 | FC 24 | FC 25 | FC 26 |
|---|:---:|:---:|:---:|:---:|
| Recorded hours | 191 | 307 | 201 | 209 |
| **T50** | **93 days** | **100 days** | **90 days** | **97 days** |

Seasons with 191 to 307 hours all reached their halfway point within the same **10-day range** (mean 95 days, SD 4.4). If I played the same amount every day, T50 would be 182 days.

![Cumulative share of play time per edition](figures/fifa_cumulative_share.png)

- **Early intensity** – daily play was **2.4–2.9× higher in the first 90 days** than in the rest of the season (and higher before the cut-off for cut-offs of 60, 90, 120 and 150 days too).
- **Consistent midpoint** – all four high-activity editions reached T50 within a **10-day range**.
- **Variable second half** – the time to reach 90% varied by **111 days** (next section).

**How far does it go?** FIFA 21, which I played during exam preparation (46 hours in its window), also has T50 = 93 days. FIFA 22 and FIFA 23, with almost no play (2 h and 13 h, in the summer after YKS and my dorm year), reached T50 after 11 and 278 days – the pattern describes the seasons I actually played, not every edition. The four main editions account for about 94% of recorded FIFA/FC hours across the 365-day windows of the seven editions with a known start, and they can be recognised early: any threshold between 5 and 15 hours in the first 30 days selects exactly these four.

**How solid is it?** Shuffling the weeks of a season reaches 50% around week 26; the real seasons reach it in week 13–15. With single-week shuffles all four editions are significant; with 4-week blocks, which keep more of the week-to-week dependence, two of four stay significant after correction. As a retrospective illustration, predicting each later high-activity edition's T50 from the average of the earlier ones misses by 5.4 days (previous edition: 8.0 days; even play: 86 days). My written-down prediction for the next edition I play a lot: **T50 ≈ 95 days**.

## 2. The halfway point is consistent – the second half is not

![T25, T50, T75 and T90 per edition](figures/season_milestones.png)

The editions agree closely at 50%, but not at the other milestones: T75 spans 51 days and **T90 spans 111 days** (193–304). I reach 50% of my recorded hours at almost the same point each season, but **the time needed to accumulate the next 40% varies from 100 to 207 days**.

T90 is not the day I stop playing: my last play day falls between day 311 and 357 in every season – for the three seasons followed by a new edition, within two months before it arrived. What differs is how much I still play in the late season.

## 3. Do other games replace FIFA?

![FIFA/FC vs all other recorded play](figures/fifa_share_seasons.png)

For FC 24–26 the new edition is almost all of my recorded play for six months. When its hours drop in spring, **other recorded games generally do not make up for it** – the exception is summer 2025, mostly Call of Duty. Games missing from the export (148 hours of Fortnite in 2025) could have, so this says nothing certain about my gaming overall. Every season also starts in autumn, so the season shape overlaps with the academic year.

## 4. When life gets in the way

![Weekly play time with life phases](figures/weekly_timeseries.png)

| Life phase | Hours per week | Days with play |
|---|:---:|:---:|
| Before the pandemic (Jun 2019 – Mar 2020) | 4.0 | 34% |
| COVID-19 lockdown (Mar – Jul 2020) | **10.3** | **84%** |
| Grade 11, exam preparation starts | 1.9 | 37% |
| **Grade 12 / YKS year** – console at home | **0.0** | **0%** |
| **Prep year fall, dorm** – console not with me | 0.5 | 6% |
| Prep year spring, after the Feb 2023 earthquakes (hybrid teaching, partly home) | 4.4 | 31% |
| University, own flat (Sep 2023 – Nov 2026) | 5.6 | 45% |

- **No gameplay was recorded in the 354 days of my YKS year**, although the console was at home. Having the console did not mean using it.
- In the dorm semester, without the console, a little play was still recorded (8 of 140 days).
- In spring 2023 teaching was partly online and I spent more time at home; the share of days with play rose from 6% to 31%. Season, course load and other things changed at the same time, so this is an association, not a measured effect of access alone.

## 5. Weekends: more often *and* longer

![Weekday vs weekend](figures/weekday_profile.png)

In the university period I play on **54% of weekend days vs 42% of weekdays** (+30%), and on days I play, weekend days are **2.15 h vs 1.57 h** (+37%). Together that is about **80% more recorded play per calendar day** (1.17 h vs 0.65 h).

## 6. Personal records

| | |
|---|---|
| Longest streak of days with play | **45 days**, ending 6 May 2020 (lockdown) |
| Longest period with no recorded play | **360 days**, ending 22 June 2022 (three days after YKS) |
| Busiest day | **13.0 hours**, 13 August 2025 |
| Busiest week | **37.0 hours**, week ending 17 August 2025 |
| Chance I play tomorrow if I played today (2019–2026) | **72%** (16% if I did not) |

---

## Statistical evidence

All tests use α = 0.05 and a Bonferroni correction where several related tests are run. Play time is heavily skewed, so rank-based tests are used instead of t-tests / ANOVA. Details and code: [`notebooks/02_hypothesis_tests.ipynb`](notebooks/02_hypothesis_tests.ipynb).

**How to read these p-values.** The hypotheses came from exploring the same data, so the tests are exploratory. Days and weeks are also not independent (lag-1 correlation ≈ 0.4–0.6; [autocorrelation chart](figures/autocorrelation.png)), which can make standard p-values too optimistic. The effect sizes remain informative; significance should be read with caution. The block-permutation check is the only test here that partly accounts for the dependence.

<details>
<summary><b>Show all tests and results</b></summary>

| Question | H₀ | Test | Result |
|---|---|---|---|
| Weekly play time across life phases | same distribution in every phase | Kruskal–Wallis + 5 pairwise Mann–Whitney U | **Rejected** (p ≈ 10⁻²³); 3 of 5 pairs significant after correction |
| Playing on a day vs life phase | independent | Chi-square test of independence | **Rejected** (p ≈ 10⁻⁹²) |
| Dorm fall vs hybrid spring, days with play | same share | Fisher's exact test | **Rejected** (p ≈ 10⁻⁸) |
| Active days spread evenly over the week | uniform | Chi-square goodness-of-fit | Borderline (p = 0.048), not reliable given dependence |
| Weekend vs weekday: how often | same probability of playing | 2×2 chi-square | **Rejected** (p ≈ 10⁻⁴) |
| Weekend vs weekday: how long on active days | not longer on weekends | one-sided Mann–Whitney U | **Rejected** (p ≈ 10⁻⁸) |
| First 90 days of a season more intense | not higher than days 90–364 | one-sided Mann–Whitney U ×4 | **Rejected** for all 4 editions |
| Play front-loaded within a season | week order is random | permutation test (10,000 shuffles) ×4 | **Rejected** for all 4; with 4-week blocks 2 of 4 stay significant after correction |
| Same early intensity for every edition | same first-90-day distribution | Kruskal–Wallis | **Rejected** (p = 0.001) – the timing is similar, the amount is not |

T50 consistency is reported descriptively (mean 95, SD 4.4, range 10 days) rather than with another test.

</details>

## Data and its limits

| Source | Content |
|---|---|
| **Sony Data Access Request – "Gameplay Online" sheet** | Recorded play time and online sessions per game per day, 27 Jun 2019 – 10 Nov 2026. Requested via PlayStation Account Management → Privacy Settings → Data Access Request. |
| Sony 2025 Wrap-Up | Hours of my top five games in 2025, typed in from the Wrap-Up screens (`data/processed/wrapup_2025.csv`), used only as a coverage check. |
| Life-phase calendar | My own timeline: school years, YKS (18–19 June 2022), dorm period, the 6 February 2023 earthquakes, move to my own flat. |

**The data is incomplete.** For 2025 the gameplay sheet holds **326 of the 667 hours** in Sony's Wrap-Up (49%). Fortnite (148 h) and God of War Ragnarök (31 h) are missing entirely, and even FC 25 and FC 26 have only 48% and 63% of their Wrap-Up hours. All results are therefore about *recorded* gameplay; totals are underestimates. The timing results assume that the recorded share of a game's play stays roughly stable over a season, which I cannot verify. Details: [`notebooks/03_extensions.ipynb`](notebooks/03_extensions.ipynb), section 1.

**Other limitations**
- Four main seasons; FIFA 21 agrees with them, FIFA 22 and 23 (almost no play) do not, and FIFA 19 started before the export.
- The hypotheses were formed from the same data (exploratory analysis).
- Consecutive days and weeks are strongly correlated.
- Life-phase boundaries are approximate, from memory.
- Seasons always start in autumn, so season timing and the academic year overlap.

**Privacy.** The Sony export also contains account, device, wallet and transaction sheets. Only the gameplay sheet is read, and the raw export is never committed (`.gitignore` blocks `*.xlsx` and `*.zip`).

## Methods in short

- **Cleaning** – `src/clean_sony_export.py` reads only the gameplay sheet and converts seconds to hours.
- **Calendar and phases** – `src/common.py` adds every day without play as zero and labels each day with its life phase; the notebooks save the result as `data/processed/daily_calendar.csv`.
- **Seasons** – a fixed 365-day window from the first day I played each edition, used identically in all notebooks.
- **T50 ("half-life")** – the informal name used here for the days needed to reach 50% of a season's recorded hours. It measures *when* play accumulates and does not assume exponential decay. T25, T75 and T90 are defined the same way.

## Notebooks

| Notebook | Content |
|---|---|
| [`01_eda.ipynb`](notebooks/01_eda.ipynb) | Data preparation, seven-year time series, life phases, FIFA/FC seasons, weekday rhythm, game mix |
| [`02_hypothesis_tests.ipynb`](notebooks/02_hypothesis_tests.ipynb) | All tests, block-permutation sensitivity check, autocorrelation |
| [`03_extensions.ipynb`](notebooks/03_extensions.ipynb) | Coverage check vs 2025 Wrap-Up, all FIFA editions, T25–T90, FIFA share of play, cut-off sensitivity, T50 prediction, personal records |

## Reproduce

```bash
pip install -r requirements.txt
python src/clean_sony_export.py path/to/your/DataReport.xlsx   # optional: rebuilds data/processed/gameplay_daily.csv
jupyter notebook notebooks/                                     # run 01, 02, 03 in order
```

The cleaned CSV is in the repository, so the notebooks run without the raw Sony export. `src/collect_psn_data.py` is an optional script that pulls trophy history through the PlayStation Network API ([PSNAWP](https://pypi.org/project/PSNAWP/)); it is not used in the analysis.

```
├── data/processed/   gameplay_daily.csv, daily_calendar.csv, wrapup_2025.csv
├── notebooks/        01_eda, 02_hypothesis_tests, 03_extensions
├── figures/          all charts
├── src/              clean_sony_export.py, common.py, collect_psn_data.py
└── requirements.txt
```

<details>
<summary><b>More figures</b></summary>

| | |
|---|---|
| ![Monthly play per season](figures/fifa_monthly_seasons.png) | ![Permutation test](figures/half_life_permutation.png) |
| ![Weekly hours by phase](figures/phases_hours_per_week.png) | ![Cut-off sensitivity](figures/cutoff_sensitivity.png) |
| ![Game mix by year](figures/game_family_by_year.png) | ![Autocorrelation](figures/autocorrelation.png) |

</details>
