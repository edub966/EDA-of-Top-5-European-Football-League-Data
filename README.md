# EDA of Top 5 European Football League Data

An exploratory data analysis and player performance scoring system built on outfield player statistics from the top 5 European football leagues (Premier League, La Liga, Bundesliga, Ligue 1, Serie A) across 8 seasons (2017–18 through 2024–25).

> **Work in progress.** The power score model is functional but the weights are still being iterated on. A basic team-level aggregation is implemented (`team_stats.csv`, plot 4); deeper team analysis and goalkeeper scoring are not yet built.

---

## What this project does

- Loads and cleans Kaggle-sourced player statistics across 8 seasons and 5 leagues
- Maps players into position groups (FW, MF, DF, GK) and computes four component scores for outfield players: attacking, progression, defensive, and pressing (goalkeepers are grouped but not scored)
- Combines component scores into a single **power score** using position-specific weightings
- Aggregates individual scores to the team level (average power score, squad size and depth per team-season; 780 team-seasons in `team_stats.csv`)
- Produces four visualisations covering player rankings, score distributions, and team strength by league

---

## Project structure

```
EDA-of-Top-5-European-Football-League-Data/
│
├── data/
│   ├── raw/                  # Raw CSV (not tracked — see Data section below)
│   └── processed/
│       ├── players_scored.csv
│       └── team_stats.csv
│
├── notebooks/
│   ├── 01_loading.ipynb      # Data loading and initial inspection
│   ├── 02_cleaning.ipynb     # Column selection and type casting
│   ├── 03_analysis.ipynb     # Scoring pipeline and team aggregation
│   └── 04_visuals.ipynb      # All four plots
│
├── src/
│   └── loader.py             # Reusable data loading function
│
├── requirements.txt
└── .gitignore
```

---

## Power score methodology

Each player is scored within their position group and season using normalised (0–1) component scores:

| Position | Attacking | Progression | Defensive | Pressing | Mistake penalty |
|----------|-----------|-------------|-----------|----------|-----------------|
| FW       | 60%       | 40%         | —         | —        | -5%             |
| MF       | 20%       | 45%         | 15%       | 20%      | -10%            |
| DF       | —         | 20%         | 80%       | —        | -25%            |

**Known limitations (WIP):**
- GK scoring not yet implemented
- Position-group normalization means scores are relative, not absolute — cross-position comparisons are not meaningful
- Scoring weights are manually set and not yet validated against ground truth (e.g. market value or awards data)

---

## Visualisations

**1. Top 20 players by position** — horizontal bar chart, one panel per position group

**2. Attacking vs progression scatter** — FW and MF only, outstanding players labelled

**3. Power score distribution by position** — violin plot showing score spread per position

**4. Team strength by league** — top 15 teams per league by best-season avg power score

---

## Data

The dataset is sourced from Kaggle and covers outfield player statistics from the Premier League, La Liga, Bundesliga, Ligue 1, and Serie A between the 2017–18 and 2024–25 seasons.

The raw CSV is not tracked in this repo due to file size. To run the notebooks you'll need to download the data and place it at:

```
data/raw/Top5_League_Players_2017to2024_dataset.csv
```

---

## Setup

```bash
# Clone the repo
git clone https://github.com/edub966/EDA-of-Top-5-European-Football-League-Data.git
cd EDA-of-Top-5-European-Football-League-Data

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter
jupyter notebook
```

Run the notebooks in order: `01` → `02` → `03` → `04`.

---

## Dependencies

```
pandas
numpy
matplotlib
seaborn
scikit-learn
adjustText
jupyter
```

---

## Roadmap

- [ ] Validate power score weights against external data (market value, Ballon d'Or rankings)
- [ ] Implement GK-specific scoring using save %, goals prevented, high claims
- [ ] Build season-over-season player development plots
- [ ] Add interactive team comparison dashboard
- [ ] Fix character encoding issues in player/team names from source data
