# Gameplan-Ranker, v1.10

Ranks Robinhood-tradable stocks by how plausibly each can reach **2.1x in 5 years (16.0% a year)**. Runs itself Mondays before 9 AM Central. The scoring design is in `PLAN.md`.

## Setup (about 15 minutes)
Upgrading from any v1? Only step 2, then run it again. The workflow file and secrets stay as they are.

Already set up v0.1? Do steps 2 and 3 again (they replace the old files), then continue from 5.

1. **Repo:** GitHub → New repository → name `Stock-Rankings` → Public → check "Add a README file" → Create.
2. **Files:** unzip, then Add file → Upload files → drag in everything inside the folder → Commit.
3. **Workflow:** Add file → Create new file → name it exactly `.github/workflows/stock-data.yml` → paste everything from `stock-data.yml` → Commit. (From v0.1: open that file, pencil icon, replace everything.)
4. **Permission:** Settings → Actions → General → Workflow permissions → Read and write → Save.
5. **SEC contact email, then first run:** Settings → Secrets and variables → Actions → New repository secret → name `SEC_CONTACT` → value: a real email address of yours (not a GitHub noreply one). The SEC requires one; the secret keeps it out of the public repo. Then Actions → Stock data → Run workflow. When it's green, open `reports/data_check.md` and send the page to Claude.
6. **Token for the Run now button:** GitHub profile picture → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token. Repository access: Only select repositories → `Stock-Rankings`. Permissions → Actions → **Read and write**. Copy it. Don't share it, including with Claude.
7. **Site:** share.streamlit.io → Create app → pick the repo, branch `main`, file `app.py` → Advanced settings → Secrets, paste this with your token → Deploy:
   ```
   REPO = "ethano1323/Stock-Rankings"
   GH_TOKEN = "your token"
   ```
8. **Discord alerts (optional):** repo Settings → Secrets and variables → Actions → New repository secret → `DISCORD_WEBHOOK` → your webhook link. Posts stocks new to the top 20.
9. **/value on the top 50:** after a good first run, ask Claude to schedule it, using `VALUE_TASK.md`.

## Using it
| Tab | Shows |
|---|---|
| Rankings | Top 20/50/100/All, with filters at left and a closer look at any stock |
| Checklists | Claude's full 21-question results for the top 50 and your watchlist |
| Speculative | Unprofitable companies, ranked only against each other |
| All stocks | Every stock and why it was or wasn't ranked |
| Track record | Each past top 20 against the S&P 500 |

## Files
| File | Does |
|---|---|
| `scripts/config.py` | Every cutoff, in one place |
| `scripts/sources.py` | Downloads from Robinhood and the SEC |
| `scripts/financials.py` | Turns filings into yearly and last-12-month numbers |
| `scripts/data_check.py` · `rank.py` | Screen and report · scoring |
| `scripts/run.py` | Runs everything in order |
| `scripts/rerank.py` | Re-ranks in seconds with the real forecasts |
| `app.py` | The site |
| `data/watchlist.csv` | Your watchlist: one ticker per line, checked whatever the rank |
| `data/buyouts.csv` | Companies being bought for cash, kept out of the ranking |
| `data/filled.json` | Filings the SEC's bulk file lacks, read directly |
| `data/` | Rankings, history and checklist results (made by the runs; don't delete) |
| `tests/test_offline.py` | 10 made-up companies with known answers |

## Troubleshooting
| Problem | Fix |
|---|---|
| `STOPPED: Robinhood's stock list didn't load` | Run again in an hour. If it repeats, Robinhood may be blocking GitHub: tell Claude |
| `STOPPED: the SEC_CONTACT secret...` | Setup step 5 |
| `STOPPED: The SEC...` | Send Claude the lines above it |
| `Save results` fails (403) | Setup step 4 |
| Run now says GitHub refused | Redo step 6; the token needs Actions: Read and write, and tokens expire |
| A scheduled run is late | GitHub's timer can lag. A backup starts at 8:43; Run now always works |
| Yellow banner on the site | The data check failed, so treat ranks as a draft and send Claude the report |
| Anything else | Send Claude the last 15 lines of the red step |

Robinhood's data feed is unofficial and can change without notice. Research tool, not financial advice.
