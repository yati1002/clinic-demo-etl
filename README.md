# clinic-demo-etl

Spark (Databricks notebooks) ETL that loads the clinic visit warehouse. Synthetic code for a Databricks demo; no real data.

## What it does

Reads the application `visits` table (written by `clinic-demo-api`), cleans it into a silver table, and builds a weekly summary gold table used by the Visit Summary dashboard.

## Notebooks

| Notebook | Reads | Writes |
|----------|-------|--------|
| `notebooks/01_silver_visits.py` | `visits` | `silver_visits` |
| `notebooks/02_gold_visit_summary.py` | `silver_visits` | `gold_visit_summary` |

Both notebooks take `catalog` and `schema` widgets (defaults: `demo_catalog`, `clinic_demo`).

## Downstream consumers

- AI/BI dashboard: **Clinic Visit Summary** (reads `gold_visit_summary`)
- Genie agent: **Clinic Visits** (reads `silver_visits` and `gold_visit_summary`)
- Job: `clinic-demo-etl-daily` (runs both notebooks)

## Docs

- `docs/DATA_DICTIONARY.md`: field mapping from the UI to the warehouse

## Related repos

- UI: `clinic-demo-ui`
- API: `clinic-demo-api`
