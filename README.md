# Why USO doesn't track the oil price

From January 2019 to April 2024 spot WTI rose 89%. USO, a US oil ETF, rose about 5%.
This project rebuilds the return on the futures a fund like USO holds, then works out where the gap came from.

![USO against the model](figures/uso_vs_model.png)

## Result

Figures are cumulative log returns in points, which can be added together. On that scale +63.8 points is a gain of 89%.

| From spot to USO | Points |
|---|---:|
| Spot oil | +63.8 |
| Roll yield, holding the front contract | −18.1 |
| Interest on the cash collateral | +10.8 |
| Fund costs, about 0.75% a year | −3.9 |
| Moving to later contracts in April 2020 (estimate) | −28.8 |
| Not explained | −19.4 |
| **USO actual** | **+4.5** |

The model's weekly returns have a 0.99 correlation with USO's, against 0.87 for spot oil.

## Key takeaways

Most of the damage from rolling came in one year. Roll yield was −33.5 points in 2020 and positive in every
later year of the data. In 2022, when the curve was mostly in backwardation, it added 14.8 points.

The choice of contracts mattered at least as much as the roll. USO moved into later contracts in April 2020, and
those recovered much less than nearby ones. That cost it an estimated 29 points.

So USO is not a long-term bet on spot oil alone. Its return also depends on the shape of the curve and on which
contracts the fund holds.

## April 2020

On 20 April 2020 spot closed at −$36.98, and the front contract closed $58 below the next one.
Between the start of March and the end of June spot fell 12%, while USO fell 63%.

![April 2020](figures/case_study_2020.png)

## Limitations

The −28.8 and −19.4 are the least certain numbers here. EIA publishes only the four nearest contracts and USO held
some further out, so the model uses half second and half third contract as a stand-in. Using only one or the other
moves the −28.8 to between −18 and −42, and the unexplained part to between −30 and −7.

Roll yield is calculated as futures return minus spot return. That means the parts add up by definition, so the
comparison with USO is the real test. It also means roll yield picks up short-term gaps between physical oil and
futures, which were large in late March 2020.

Some smaller points:

- The roll date matters. Rolling 2 to 10 business days before expiry gives a roll yield of −23 to −11 (notebook 07).
- Expiry dates ignore exchange holidays. About 8 are one day out, which changes the total by about 0.3 points.
- A log return can't use a negative price, so spot is carried forward for 20 April 2020 and the fall from $18.31
  to $8.91 is counted the next day.
- EIA's futures data ends in April 2024.

## Method

1. `02_data_pull` gets spot and the four nearest WTI futures from the EIA API.
2. `03_curve_shape` plots the second contract minus the first, to show contango and backwardation.
3. `04_roll_adjusted` builds a continuous futures return, rolling four business days before expiry.
   Each day's return compares a contract with itself, so switching contracts doesn't create a false jump.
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
