# M&A Target Intelligence Engine

A Python engine that screens public companies as M&A acquisition targets, scoring each against a defined acquirer thesis and stress-testing the ranking across different buyer profiles.

## The acquirer thesis

The screen is built around a specific strategic buyer: **a large enterprise-software incumbent seeking to acquire a growth asset to defend against AI-native disruption.** This buyer already has scale, profitability, and a strong balance sheet — what it lacks, and is buying, is growth and innovation momentum. That thesis drives the scoring weights: growth and quality of earnings are rewarded heavily, while cheap valuation and low leverage are de-emphasised, because they are not what this acquirer is short of.

## What the engine does

A six-step pipeline, fully reproducible end to end:

1. **Ingest** — pulls live financial fundamentals for a universe of public companies via the Yahoo Finance API.
2. **Clean** — coerces data types and handles missing values through median imputation, dealing with the messiness of real-world financial data.
3. **Score** — normalises six metrics (revenue growth, profitability, return on equity, valuation, leverage, and free cash flow yield, meaning free cash flow divided by market value) to a common scale, applies thesis-driven weights, and produces a 0–100 target score.
4. **Tier** — buckets each company into Pursue / Monitor / Pass using a deliberately strict threshold, keeping the shortlist small and actionable.
5. **Stress-test** — re-scores every company under three different acquirer profiles (growth-defense, value-disciplined, balance-sheet-cautious) to separate thesis-robust targets from thesis-dependent ones.
6. **Deliver** — exports a multi-sheet Excel report and a growth-versus-valuation strategic visual.

The stress test shows how each company's rank changes with the buyer. In the run of 1 December 2026, NVIDIA ranked first under all three buyer profiles, and Alphabet ranked second under all three. Intel was excluded for missing data, so nine companies were ranked.

## Tools used

- **Python** — core language
- **pandas** — data cleaning, transformation, and scoring logic
- **yfinance** — live financial data from the Yahoo Finance API
- **matplotlib** — the growth-versus-valuation strategic matrix
- **openpyxl** — multi-sheet Excel report export

## How to run

```bash
pip install -r requirements.txt
python ma_engine.py
```

The script prints the rankings, tiers, and sensitivity analysis to the console, and writes `ma_target_report.xlsx` and `ma_target_matrix.png` to the project folder.

## What I learned

I built this as my final project for Stanford Code in Place 2026, coming in with no prior programming background. Beyond the Python fundamentals, the real lesson was in translation: turning a strategic question into measurable criteria, handling data that rarely arrives clean, and being honest about what a model can and can't see. The hardest and most valuable part wasn't writing the code, but what the code should measure and being able to defend those choices.


## Robustness

Moving each weight by 5 points (`analysis/weight_sensitivity.py`) leaves NVIDIA first in all 36 scenarios and Alphabet second in 35. The one change is Apple moving to second under the growth-defence profile when return on equity is raised by 5 points. One-page memo: [analysis/ma_target_memo.md](analysis/ma_target_memo.md).

## Limits

- **Data:** Yahoo Finance fields, not audited filings. Companies with a missing metric are excluded and listed, not filled with the median.
- **Universe:** ten large-cap technology companies. Not a take-private or add-on universe yet.
- **Weights and tiers:** the scenario weights and the 60 and 40 cut-offs are judgement, not calibrated.
- **Not yet used:** the screen has no purchase price, so it can't say whether a target is cheap to buy.
- **Next:** SEC filings as the source, a wider universe, and a price from the precedent-transactions premium.

---

*This is a learning project and a first-pass screening prototype. It is not investment advice and does not make acquisition recommendations on its own.*

