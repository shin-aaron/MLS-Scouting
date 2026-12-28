# Finding Value: Chicago Fire Recruitment Analysis (MLS 2023–2026)

Where can Chicago Fire FC find players who produce more than their salary suggests? I built a SQLite database of four MLS seasons and used SQL and Python to compare pay with performance, find Chicago's weakest positions and shortlist players worth scouting.

Performance is measured with **goals added (g+)**, American Soccer Analysis's estimate of how much a player's actions change his team's chances of scoring and conceding.

## Key findings

- **Pay only weakly tracks performance.** Within each position, pay rank and g+ per 90 rank had a correlation of just 0.13 to 0.25 across four seasons.
- **Chicago's weakest positions in 2026 were defensive midfield and fullback.** Weighted by minutes, they ranked around the 27th and 40th percentile in MLS. The defensive midfield result rests on a single player.
- **Five leads held up across two seasons.** Of the top 10 affordable candidates at those positions, five also ranked above the 70th percentile in 2025.
- **Past performance helps predict the next season, modestly.** A linear regression had 14% lower error than guessing each position's average, and 9% lower than assuming a player repeats last season.

![Chicago Fire 2026 by position](report/position_strength.png)
![Pay vs. performance, MLS 2026](report/pay_vs_performance.png)

## Players worth scouting

Percentiles compare g+ per 90 with players at the same position. Higher is better.

| Player | Club (2026) | Position | Age | 2026 | 2025 |
|---|---|---|---|---|---|
| Kalani Kossa-Rienzi | Seattle Sounders | Fullback | 24 | 82 | 89 |
| Alonso Coello | Toronto FC | Def. midfield | 27 | 98 | 83 |
| Zavier Gozo | Real Salt Lake | Fullback | 19 | 99 | 77 |
| Peyton Miller | New England | Fullback | 19 | 100 | 73 |
| Ralph Priso | Vancouver Whitecaps | Def. midfield | 24 | 91 | 72 |

**Shortlist rules:** not on Chicago, at least 1,080 minutes in 2026, performance at or above the 80th percentile and pay at or below the 40th. The 70th percentile consistency bar for 2025 was chosen after seeing the results.

## Data

Source: [American Soccer Analysis](https://www.americansocceranalysis.com/), through the `itscalledsoccer` Python package. Salaries come from MLS Players Association releases.

| Table | One row represents | Rows |
|---|---|---|
| `teams` | a team | 31 |
| `players` | a player | 3,641 |
| `salaries` | a player in a season | 3,844 |
| `player_stats` | a player, season and team | 3,478 |
| `goals_added` | a player, season, team and action type | 19,308 |

## Method

1. **Load and check.** Python fetches the data and builds the database. Primary and foreign keys caught traded players whose stats had been combined into one row.
2. **One row per player-season.** SQL totals minutes and g+ before joining them to salaries, so no salary is counted twice.
3. **Rank within position.** `PERCENT_RANK()` ranks pay and g+ per 90 by season and position, using players with at least 1,080 minutes (12 full matches).
4. **Predict.** A linear regression uses last season's g+ per 90, minutes and position. It trains on seasons ending 2024 and 2025 and is tested on 2026.

| Approach (2026 test) | Mean absolute error, g+ per 90 |
|---|---|
| Position average | 0.0486 |
| Same as last season | 0.0460 |
| Linear regression | 0.0417 |

## Limitations

- **Salaries are not acquisition costs.** Transfer fees, contract length and MLS roster rules are not included. The shortlist is a starting point for scouting.
- **2026 salaries are from April.** Later signings, including Robert Lewandowski, are not covered. Earlier seasons use the latest release of each year.
- **Outfield players only.** Goalkeepers are not analyzed.
- **One position per player.** It is ASA's primary position, not season-specific. Players without one are excluded.
- **g+ does not capture everything,** especially some off-ball work.
- **The prediction test covers regular players only,** with 1,080+ minutes in consecutive seasons.

## Project structure

```
src/fetch_data.py          download the raw data
src/build_db.py            build the SQLite database
src/analysis.py            position ranking, shortlist, consistency check
src/predict.py             next-season prediction test
src/pay_vs_performance.py  correlations and chart
src/position_chart.py      position strength chart
sql/                       schema and analysis queries
report/                    charts
```

## How to run

From the project folder:

```bash
pip install pandas matplotlib scikit-learn itscalledsoccer pyarrow
python src/fetch_data.py
python src/build_db.py
python src/analysis.py
python src/predict.py
python src/pay_vs_performance.py
python src/position_chart.py
```

The source data can be updated over time, so a fresh download may give slightly different numbers.
