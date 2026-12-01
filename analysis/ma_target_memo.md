# M&A target screen: one-page memo

**Question.** Which large technology companies best fit a buyer that wants growth and quality of earnings, and how robust is that ranking to the assumptions?

**Answer.** NVIDIA ranks first under all three buyer profiles. Alphabet ranks second under all three. Only NVIDIA is rated "Pursue".

**Method.**
- Nine companies scored on six measures: revenue growth, profit margin, return on equity, valuation (price to earnings), leverage, and free cash flow yield (free cash flow divided by market value).
- Three buyer profiles with different weights: growth-defence, value-disciplined and balance-sheet-cautious. Each profile's weights sum to 100%.
- Robustness test: each weight moved up and down by 5 points, rescaled, and the top three recorded (`analysis/weight_sensitivity.py`).

**Result of the robustness test.**
- NVIDIA first in 36 of 36 scenarios. Alphabet second in 35 of 36.
- The one change: under the growth-defence profile with return on equity raised by 5 points, Apple moves to second place.

**Limits.**
- Data from Yahoo Finance, not company filings. The next step is to switch to SEC filings, which project 1 already uses.
- Nine large technology companies only. Intel was excluded for missing data.
- The screen has no purchase price, so it cannot say whether a target is cheap to buy.
- Weights and tier cut-offs are judgement.
