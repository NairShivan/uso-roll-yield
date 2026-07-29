# USO vs. Spot Oil: Decomposing ETF Tracking Error

**Question:** Why does the USO oil ETF drift away from spot crude over time,
and how much of that drift is roll yield from the shape of the WTI futures curve?

**TL;DR:** _(headline finding goes here once Phase 6 is done)_

## Approach
Decomposes USO's total return into spot-price movement, roll yield (from
contango/backwardation in the WTI curve), and collateral yield. Validated
against USO's actual returns, with the 2020 super-contango episode as a case study.

## Data sources
- WTI futures / spot: EIA API
- USO & continuous contracts: yfinance

## Repo structure
_(brief tree)_

## How to run
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your EIA key
4. `python check_setup.py`

## Skills demonstrated
Time-series data engineering, futures term-structure reconstruction,
return decomposition, reproducible research pipeline.