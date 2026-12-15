# Running Shoe Assistant (IS3329 Deliverable 3)

A working prototype that helps staff in independent sports shops turn a customer's needs,
written in everyday language, into a ranked shortlist of in-stock running shoes, with a
catalogue-based reason and trade-off for each.

- **AI component:** Claude Haiku (Anthropic API) reads the staff notes into a structured
  profile, then ranks the matching in-stock shoes and explains each choice.
- The rule-based mocks from D2 are kept behind the same interfaces, so the app and the tests
  also run with no API key (`AI_MODE=mock`).
- All catalogue, stock and customer data is synthetic. Brand and model names are fictional.

## Install
```
git clone https://github.com/conorwiley/git-repository-IS3329.git
cd git-repository-IS3329
python -m venv .venv
```
Activate the virtual environment:
- Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
- macOS / Linux: `source .venv/bin/activate`

Then install the packages:
```
python -m pip install -r requirements.txt
```

## Configure the AI
Copy `.env.example` to `.env` and fill it in. `.env` is in `.gitignore` and is never committed.

| Setting | Meaning |
|---|---|
| `AI_MODE` | `claude` uses Claude Haiku; `mock` uses the rule-based mocks (default) |
| `ANTHROPIC_API_KEY` | Your key from the Claude Console (only needed for `claude`) |
| `AI_MODEL` | Claude model ID (default `claude-haiku-5-5`) |
| `AI_TIMEOUT_SECONDS` | How long to wait for Claude before showing the fallback (default 15) |
| `AI_SIMULATE` | Demo only: `error` or `bad_output` makes the ranker fail on purpose |

## Run
```
python app.py
```
Open http://127.0.0.1:5000 in a browser. The page shows which AI is in use.

Example notes to try:
- `soft road shoes for a marathon, size 9, budget 200` (shortlist)
- `size nine, up to a hundred euro, something firm for racing` (Claude reads this; the mock cannot)
- `trail shoes, my knee hurts` (stopped by the safety check before any AI call)
- `wide trail shoes, size 12, budget 200` (no match)

To show AI failure handling, set `AI_SIMULATE=error` or `AI_SIMULATE=bad_output` in `.env`
and restart the app.

## Test
```
pytest -v
```
The automated tests never call the real API: Claude is replaced with a fake client
(`tests/fakes.py`) so timeouts, errors and bad output can be tested on demand.

Optional live checks against the real Claude API (costs a fraction of a cent):
- PowerShell: `$env:AI_LIVE_TESTS="1"; pytest tests/test_live_claude.py -v`
- macOS / Linux: `AI_LIVE_TESTS=1 pytest tests/test_live_claude.py -v`

## Project structure
| Folder | Component (D1) | Prototype label |
|---|---|---|
| `templates/` | Staff web app | Simplified |
| `api/` | Application API | Simplified |
| `staff_accounts/` | Staff accounts | Mocked |
| `workflow/` | Recommendation workflow | Built |
| `needs_extraction/` | Needs extraction (AI) | Built (Claude Haiku), mock kept for tests |
| `ranking/` | Ranking and explanation (AI) | Built (Claude Haiku), mock kept for tests |
| `safety/` | Safety checks | Built |
| `catalogue/` | Catalogue and stock | Simplified |
| `catalogue/stock_system.py` | Shop stock system | Deferred |
| `event_log/` | Feedback and logging | Simplified |
| `settings.py` | Configuration (AI mode, model, timeout) | |
| `data/` | Synthetic catalogue and stock | |
| `tests/` | Automated tests | |
