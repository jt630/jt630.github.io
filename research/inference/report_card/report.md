# Report card (proposal A)

Grades the site's own predictions against what happened. Errors are
measured against the actual close, as a share of it.

## Auction price estimates

Read 88 versions of data/auction_lots.yaml; 642 lots ever had an estimate.

| Estimate | Lots graded | Typical miss | Within 25% | Close vs estimate |
|---|---|---|---|---|
| comp_median | 392 | 38% | 35% | 1.06x |
| comp_wavg | 392 | 36% | 35% | 1.01x |
| current bid at the time (baseline) | 270 | 68% | 22% | 3.09x |

comp_median by category (15+ lots):

- Firearms: 83 lots, typical miss 25%, closes ran 1.05x the estimate
- Vehicles: 152 lots, typical miss 38%, closes ran 0.98x the estimate
- Small Engines & Appliances: 157 lots, typical miss 47%, closes ran 1.19x the estimate

## Forecaster (proposal C)

13 forecasts saved; none of those lots have closed yet.

## Dinger Palooza picks

Final weeks on file: 1, 2, 3, 9.
- Draft order vs home runs: 159 picks, rank correlation -0.05 (permutation p 0.52)
- Projected HR vs home runs: 44 picks, rank correlation -0.14 (permutation p 0.37)
- picks 1-10: 1.52 HR per pick-week (33 pick-weeks)
- picks 11-20: 1.19 HR per pick-week (27 pick-weeks)
- picks 21+: 1.22 HR per pick-week (99 pick-weeks)

## Not graded yet

- Forester service schedule: the file lists features, not dated predictions.
- Car deal ratings: listings aren't followed to a sale price.
