# USO vs. Spot Oil: Decomposing ETF Tracking Error

**Question:** Why does the USO oil ETF drift away from spot crude over time,
and how much of that drift is roll yield from the shape of the WTI futures curve?

**Finding:** From January 2019 to April 2024, spot WTI rose 89% while USO rose about 5%.
In cumulative log terms that is +63.8 against +4.5. The gap breaks down as follows:

| Step from spot to USO | Log points |
|---|---:|
| Spot oil | +63.8 |
| Roll yield, holding the front contract | −18.1 |
| Interest on collateral | +10.8 |
| Fund costs (about 0.75% a year) | −3.9 |
| Moving to later contracts from April 2020 | −28.8 |
| Not explained by the model | −19.4 |
| **USO actual** | **+4.5** |

![USO against the model](figures/uso_vs_model.png)

Most of the damage came in 2020. Front-contract roll yield was −33.5 log points that year
and positive in every year from 2021. In late April 2020 USO also moved into later
contracts, which recovered far less when nearby prices rebounded.
Of the 19.4 points the model cannot explain, 12.3 arose between 17 and 30 April 2020.

The model that follows USO's changes in holdings has a 0.99 correlation with USO's weekly
returns, against 0.95 for a model that always holds the front contract.

## Approach
1. Pull spot WTI and the four nearest futures from the EIA API.
2. Measure the curve's slope (second contract minus first) to see contango and backwardation.
3. Build a continuous futures return that rolls four business days before expiry. Each day's
   return compares a contract with itself, so roll dates create no false jumps.
4. Split the return, in logs: total = spot + roll yield + collateral interest.
5. Compare the result with USO, including USO's move into later contracts in April 2020.

![Return decomposition](figures/return_decomposition.png)

## Case study: April 2020
On 20 April 2020 spot WTI closed at −$36.98 and the front contract at −$37.63, $58 below the
second contract. Between 2 March and 30 June 2020 spot fell 13 log points and USO fell 99.

![April 2020](figures/case_study_2020.png)

A log return cannot use a negative price. Spot is carried forward for that one day, so the
fall from $18.31 on 17 April to $8.91 on 21 April is still counted in full.

## Limitations
- Roll yield is defined as futures return minus spot return, so the parts add up by
  construction. The comparison with USO is the independent test.
- Expiry dates follow the exchange rule but ignore exchange holidays.
- EIA publishes the nearest four contracts as ranked series, and stopped in April 2024. USO held
  contracts further out than that in 2020, so its holdings are approximated as half second and
  half third contract.
- USO's own roll dates differ from the model's, and USO's market price can differ from the value
  of its holdings.

## Data sources
- WTI spot and futures: EIA API (RWTC, RCLC1 to RCLC4)
- 3-month Treasury bill rate: FRED (DTB3)
- USO prices: Yahoo Finance, through yfinance
- USO holdings and costs: USO's SEC filings
  ([April 16, 2020 8-K](https://www.sec.gov/Archives/edgar/data/1327068/000117120020000242/i20244_uso-8k.htm),
  [April 27, 2020 8-K](https://www.sec.gov/Archives/edgar/data/1327068/000117120020000302/i20277_uso-8k.htm),
  [2023 10-K](https://www.sec.gov/Archives/edgar/data/1327068/000141057824000108/uso-20231231x10k.htm))

## Repo structure
```
notebooks/
  02_data_pull.ipynb        EIA data and cleaning
  03_curve_shape.ipynb      contango and backwardation over time
  04_roll_adjusted.ipynb    continuous futures return
  05_decomposition.ipynb    spot, roll and collateral
  06_uso_validation.ipynb   comparison with USO and the 2020 case study
figures/                    saved charts
data/processed/             created by the notebooks, not committed
```

## How to run
1. Install [uv](https://docs.astral.sh/uv/), then run `uv sync`.
2. Copy `.env.example` to `.env` and add a free EIA API key.
3. Run `uv run python check_setup.py`, then `uv run jupyter lab`.
4. Run notebooks 02 to 06 in order.
