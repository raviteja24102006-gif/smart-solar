# SolarSmart

A runnable Flask + SQLite information and solar sizing application for India.

## Run locally

1. Install Python 3.10 or newer.
2. In this folder, create and activate a virtual environment (optional but recommended):
   `python -m venv .venv` then Windows: `.venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Start: `python app.py`
5. Open `http://127.0.0.1:5000`

On first launch, `solarsmart.db` is created and populated from the seed data in `database.py`.

## Updating subsidy content

Subsidy records live in the `subsidies` SQLite table. The seed data preserves a source URL and a `checked_on` date. Update values only after checking the official PM Surya Ghar/National Portal and the relevant DISCOM portal. This app deliberately labels estimates and does not promise eligibility.

## Notes

The calculator is an educational pre-screening tool, not an engineering design or a subsidy approval system. Costs, generation, tariffs and policies vary by location and site.
