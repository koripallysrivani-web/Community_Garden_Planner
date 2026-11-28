# Community Garden Planner

A local-first Python application for tracking community garden beds, plants, sowing dates, expected harvest dates, harvest notes and yields.

## Features

- Modern desktop dashboard built with Tkinter (no GUI framework installation required).
- Interactive terminal menu: `python main.py --cli`.
- Add, edit and delete garden records.
- Defensive validation for required fields, ISO dates, harvest-date order, status values and quantity boundaries.
- Automatic JSON + CSV persistence in `data/`; changes survive restarts.
- Keyword and status filtering.
- Executive metrics: record count, distinct beds and plant types, harvested records, total and average harvest yield.
- Overdue and ready-to-harvest warnings.
- Markdown report, plain-text audit log and CSV report exports in `reports/`.
- Matplotlib status chart in `charts/`.
- Bulk CSV import with required-column checks and row-by-row error reporting.
- Corrupt JSON is backed up as `garden_records.corrupt.json` and the app starts with a clean dataset.

## Requirements

- Python 3.10+
- Tkinter (included with most standard Python installations)
- Matplotlib for chart generation (`pip install -r requirements.txt`)

## Run

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

To use the required terminal interface:

```bash
python main.py --cli
```

## Data format

CSV columns: `id, bed, plant, sowing_date, expected_harvest_date, status, harvest_notes, quantity_kg`

Dates use `YYYY-MM-DD`. Valid statuses are `Planned`, `Growing`, `Ready`, and `Harvested`. Quantity is in kg and must be between 0 and 100000.

## Sample dataset

`data/garden_records.json` and `data/garden_records.csv` contain 40 demo records. These are sample records and can be replaced with your own garden data.

## Project layout

```text
community_garden_planner/
├── main.py
├── requirements.txt
├── README.md
├── garden_planner/
│   ├── models.py
│   ├── storage.py
│   ├── logic.py
│   ├── reports.py
│   ├── gui.py
│   └── cli.py
├── data/
│   ├── garden_records.json
│   └── garden_records.csv
├── reports/
└── charts/
```
