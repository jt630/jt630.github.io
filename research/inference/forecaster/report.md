# Forecaster (proposal C)

Learned from 11038 lots seen open and then closed.

## Backtest: trained on 2026-10 (9093 lots), forecast 2026-11 (1945 lots)

| Guess | Typical miss | Within 25% |
|---|---|---|
| Forecaster | 13.6% | 73% |
| Current bid as the close | 14.3% | 67% |

By category (40+ test lots), forecaster vs current bid:

- Firearms: 9% vs 12% over 67 lots
- Small Engines & Appliances: 10% vs 9% over 55 lots
- Bikes & Recreation: 11% vs 12% over 46 lots
- Electronics: 12% vs 15% over 44 lots
- Other: 14% vs 14% over 1293 lots
- Jewelry & Valuables: 15% vs 14% over 222 lots
- Vehicles: 17% vs 16% over 177 lots

Shrink factor picked on the training data's last 14 days: 0.75 (0 = trust the bid, 1 = trust the full lift). Live model uses 0.5.

## Open lots: 13 forecast

| Lot | Bid now | Hours left | Forecast close | Basis |
|---|---|---|---|---|
| Lot #402: 2019 HONDA ACCORD - 92K MILES! REARVIEW CAMERA! | $8,000 | 12.5 | $10,370 | cat+hours (25 past lots) |
| Lot #401: 2020 FORD FUSION -96K MILES! | $3,200 | 12.5 | $4,148 | cat+hours (25 past lots) |
| Lot #405: 2015 SUBARU LEGACY - TINTED WINDOWS! | $2,050 | 12.5 | $2,657 | cat+hours (25 past lots) |
| Lot #404: 2015 FORD EDGE TITANIUM - DUAL-EXHAUST OUTLETS! | $1,550 | 12.5 | $2,009 | cat+hours (25 past lots) |
| Lot #499: Christensen Arms Model 14 Bolt-Action Rifle, .300  | $1,050 | 12.5 | $1,247 | hours (744 past lots) |
| Lot #403: 2017 VOLKSWAGEN PASSAT - TINTED WINDOWS! | $950 | 12.5 | $1,231 | cat+hours (25 past lots) |
| Lot #4003: Smith & Wesson Model 28 'Highway Patrolman' .357  | $600 | 12.5 | $712 | hours (744 past lots) |
| Lot #4000: 1938 Izhevsk Mosin-Nagant M91/30 Rifle 7.62x54R,  | $270 | 12.5 | $321 | hours (744 past lots) |
| Lot #4002: Norinco NHM 91 7.62x39mm Semi-Auto Rifle, China,  | $180 | 12.5 | $202 | hours+bid (49 past lots) |
| 2007 US Mint Denver Uncirculated Coin Set - 14 Coins w/Presi | $22 | 12.5 | $33 | cat+hours (75 past lots) |
| Lot #4024: 2017 United States Mint Uncirculated 10 Coin Set  | $22 | 12.5 | $33 | cat+hours (75 past lots) |
| 2013 US Mint Uncirculated Coin Set Philadelphia – 14 Coins,  | $21 | 12.5 | $32 | cat+hours (75 past lots) |
| Lot #4010: 1972-S Eisenhower Silver Dollar, MS69, 40% Silver | $21 | 12.5 | $32 | cat+hours (75 past lots) |

Saved to forecasts.yaml; the report card grades these once they close.
