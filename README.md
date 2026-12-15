# Running Shoe Assistant (IS3329 Deliverable 2)

A prototype assistant that helps staff in independent sports shops turn a customer's
needs, written in everyday language, into a ranked shortlist of in-stock running shoes,
with a catalogue-based reason and trade-off for each.
The AI components are mocked behind their interfaces for D2 but will be replaced for D3.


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

## Run
```
python app.py
```
Open http://127.0.0.1:5000 in a browser.

Example notes to try:
- `soft road shoes for a marathon, size 9, budget 150` (shortlist)
- `trail shoes, my knee hurts` (stopped by the safety check)
- `wide trail shoes, size 12, budget 200` (no match)

## Test
```
pytest -v
```

## Project structure
| Folder | Component (D1) | Prototype label |
|---|---|---|
| `templates/` | Staff web app | Simplified |
| `api/` | Application API | Simplified |
| `staff_accounts/` | Staff accounts | Mocked |
| `workflow/` | Recommendation workflow | Built |
| `needs_extraction/` | Needs extraction (AI) | Mocked in D2 |
| `ranking/` | Ranking and explanation (AI) | Mocked in D2 |
| `safety/` | Safety checks | Built |
| `catalogue/` | Catalogue and stock | Simplified |
| `catalogue/stock_system.py` | Shop stock system | Deferred |
| `event_log/` | Feedback and logging | Simplified |
| `data/` | Synthetic catalogue and stock | |
| `tests/` | Automated tests | |