# Moldovan leu (MDL) official exchange rates, daily since 2021

Official daily exchange rates of the Moldovan leu, set by the National Bank of Moldova (BNM), in plain CSV:
2,179 days from 1 January 2021 to 19 December 2026, 42 currencies, no missing dates.

Look up one day in a browser, in Romanian, Russian or English: [bancnota.com/en/rates/archive](https://bancnota.com/en/rates/archive).
The same files are on [Kaggle](https://www.kaggle.com/datasets/dragoresetnic/moldovan-leu-mdl-official-exchange-rates).
Live files, updated every day, are on the open data page: [bancnota.com/en/rates/data](https://bancnota.com/en/rates/data).

## Files

| File | Contents |
|---|---|
| `data/rates_long.csv` | `date, currency, mdl_per_unit`: one row per day and currency |
| `data/rates_wide.csv` | one row per day, one column per currency |
| `data/monthly_averages.csv` | `month, currency, average, minimum, maximum, days, complete` |

```python
import pandas as pd
rates = pd.read_csv("data/rates_wide.csv", index_col="date", parse_dates=True)
rates["EUR"].plot()
```

## Good to know

- **Rates are per one unit.** The BNM quotes some currencies per 10, 100 or 1,000 units (for example 100 JPY). Here every
  value is divided by that number, so 1 unit of the currency = `mdl_per_unit` lei.
- **Every calendar day is present.** On weekends and holidays the BNM's last published rate stays valid, so it repeats.
- **Until 18 December 2021 there are only five currencies:** EUR, USD, RON, RUB and UAH. The BNM's daily file had no others.
- **Two currencies end early.** The Croatian kuna (HRK) and the Bulgarian lev (BGN) stop after their countries adopted the euro.
- **Averages are calculated here,** as the mean of all calendar days. `complete` is `false` when a month has days missing.
  For tax or accounting, use the averages that the BNM or the tax service publishes.
- These are official reference rates, not the rates banks and exchange offices buy and sell at.

## Newer data

This is a snapshot. Files that are updated every day: `https://bancnota.com/curs/eur.csv` (any currency code in lower
case). To rebuild `data/` from them, run `python3 build.py`.

## How to cite

Please credit: *National Bank of Moldova, processed by [Bancnota](https://bancnota.com)*.

For a full reference, use [CITATION.cff](CITATION.cff). On GitHub, **Cite this repository** turns it into APA or BibTeX.

## Source and licence

Source: National Bank of Moldova ([bnm.md](https://www.bnm.md/en/official_exchange_rates)), data under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). **The data was processed:** values were converted to one unit of
currency, and the monthly figures were calculated from the daily ones.

This dataset is published under the same licence. The full text is in [LICENSE](LICENSE). The script `build.py` may be
used under the same terms. Bancnota is made by [Ambre Group](https://ambregroup.eu). Not affiliated with the National Bank of Moldova. Provided as is, without warranty.
