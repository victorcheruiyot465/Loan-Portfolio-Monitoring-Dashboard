# Loan Portfolio Monitoring Dashboard

A portfolio-monitoring starter project using Python, SQL and PostgreSQL concepts. It calculates arrears ageing, repayment rates, portfolio-at-risk (PAR) and non-performing-loan (NPL) ratios from account and repayment records.

## Quick start
```bash
pip install -r requirements.txt
python -m src.run
pytest -q
```
The default run uses synthetic sample data and SQLite so the demonstration runs locally without a database server. For PostgreSQL deployment, use `sql/schema_postgres.sql` and configure your database connection in your own environment; never commit credentials.

## Metrics and definitions
- **Outstanding balance:** principal outstanding at the reporting date.
- **Arrears days:** days between the contractual due date and reporting date for an unpaid instalment.
- **PAR30:** outstanding balance on accounts with at least one instalment more than 30 days overdue, divided by total outstanding balance.
- **NPL ratio:** NPL outstanding balance divided by total outstanding balance. This demo uses 90+ days past due as an illustrative classification; align the rule to the institution's approved policy.
- **Repayment rate:** repayments received during the reporting period divided by scheduled amount due in that period.

## Files
- `sql/schema_postgres.sql` — PostgreSQL relational schema
- `src/portfolio.py` — metric calculations and reporting
- `src/run.py` — generates example report and chart
- `tests/` — metric checks

All sample records are synthetic. Confirm accounting definitions, write-off treatment, restructures and reporting cut-offs with the institution before operational use.


## Interactive dashboard

Start the local dashboard with `streamlit run app.py` after installing `requirements.txt`. The dashboard uses the existing project workflow and clearly labels sample data and model limitations.
