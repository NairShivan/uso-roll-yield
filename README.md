# Why USO doesn't track the oil price

From January 2019 to April 2024 spot WTI rose 89%. USO, a US oil ETF, rose about 5%.
This project rebuilds the futures return behind a fund like USO and works out where the gap came from.

![USO against the model](figures/uso_vs_model.png)

## Result

All figures are cumulative log returns in points, because they add up. (+63.8 points is a gain of 89%.)

| From spot to USO | Points |
|---|---:|
| Spot oil | +63.8 |
| Roll yield, holding the front contract | −18.1 |
| Interest on the cash collateral | +10.8 |
| Fund costs, about 0.75% a year | −3.9 |
| Moving to later contracts in April 2020 (estimate) | −28.8 |
| Not explained | −19.4 |
| **USO actual** | **+4.5** |

The model's weekly returns have a 0.99 correlation with USO's. Spot oil's have 0.87.

## Key takeaways

- **One year did most of the damage.** Roll yield was −33.5 points in 2020 and positive in every year after that.
- **Roll yield can help as well as hurt.** In 2022 the curve was mostly in backwardation and roll yield added 14.8 points.
- **What the fund held mattered at least as much as the roll.** Moving to later contracts in April 2020 cost USO an
  estimated 29 points, because those contracts recovered much less than nearby ones.
- **USO is not a long-term bet on spot oil.** The return also depends on the shape of the curve and on which
  contracts the fund holds.

## April 2020

On 20 April 2020 spot closed at −$36.98. The front contract closed $58 below the next one.
From the start of March to the end of June spot fell 12% and USO fell 63%.

![April 2020](figures/case_study_2020.png)

## Limitations

- **The −28.8 and −19.4 are the least certain numbers.** EIA publishes only the four nearest contracts and USO
  held some further out, so the model uses half second and half third contract as a stand-in. Using only one
  or the other moves the −28.8 to between −18 and −42, and the unexplained part to between −30 and −7.
- **Roll yield depends on the roll date.** Rolling 2 to 10 business days before expiry gives −23 to −11
  (notebook 07).
- **Roll yield is futures return minus spot return.** It also picks up short-term gaps between physical oil
  and futures, which were large in late March 2020. The parts add up by definition, so the comparison with
  USO is the real test.
- **Expiry dates ignore exchange holidays.** About 8 are one day out, which changes the total by about 0.3 points.
- **A log return can't use a negative price.** Spot is carried forward for 20 April 2020, so the fall from
  $18.31 to $8.91 is counted the next day.
- **EIA's futures data ends in April 2024.**

## Method

1. `02_data_pull` gets spot and the four nearest WTI futures from the EIA API.
2. `03_curve_shape` plots the second contract minus the first, to show contango and backwardation.
3. `04_roll_adjusted` builds a continuous futures return, rolling four business days before expiry.
   Each day's return compares a contract with itself, so the roll creates no false jump.
4. `05_decomposition` splits the return into spot, roll yield and interest.
5. `06_uso_validation` compares the result with USO.
6. `07_roll_date_test` repeats the roll yield calculation with different roll dates.

## Run it

You need [uv](https://docs.astral.sh/uv/) and a free [EIA API key](https://www.eia.gov/opendata/).

1. Run `uv sync`.
2. Copy `.env.example` to `.env` and add your key.
3. Run `uv run jupyter lab`, then run notebooks 02 to 07 in order.

## Sources

EIA (spot RWTC, futures RCLC1 to RCLC4), FRED (3-month T-bill, DTB3), Yahoo Finance (USO prices), and
USO's filings: [8-K, 16 April 2020](https://www.sec.gov/Archives/edgar/data/1327068/000117120020000242/i20244_uso-8k.htm),
[8-K, 27 April 2020](https://www.sec.gov/Archives/edgar/data/1327068/000117120020000302/i20277_uso-8k.htm),
[10-K for 2023](https://www.sec.gov/Archives/edgar/data/1327068/000141057824000108/uso-20231231x10k.htm).
