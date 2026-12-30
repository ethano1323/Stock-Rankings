# Scheduled Claude task: /value on the top 15 (rules version 2)
Mondays and Fridays, 9:30 AM Central. Repo: `ethano1323/Stock-Rankings`. At most 6 stocks a run, so each gets a real look; the rest wait in `data/value_queue.csv`.

## Rating scale (Ethan's own definitions)
| Rating | Meaning |
|---|---|
| Buy | Meets all or nearly all of the 21 questions (1-3 misses, each with a reasonable explanation) |
| Overweight | Favorable inside a fund: clearly expected to beat the market, but not quite a Buy |
| Hold | Expected to about match the market over 5-10 years |
| Pass for Now | Expected to trail the market |
| Fade | Serious risk of stagnating or failing |

The rating follows the estimated yearly return and the size of the risks, never the model's rank. Missing the 16% goal alone doesn't make a stock a Pass.

## Answers
Yes, No or Not found. No "Partial". "Not found" only after actually looking, and it never counts against the stock.
