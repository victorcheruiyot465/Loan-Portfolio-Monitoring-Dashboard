import pandas as pd

def calculate_portfolio_metrics(loans, instalments, report_date):
    report_date = pd.Timestamp(report_date)
    loans = loans.copy()
    inst = instalments.copy()
    inst["due_date"] = pd.to_datetime(inst["due_date"])
    inst["arrears_days"] = (report_date - inst["due_date"]).dt.days.clip(lower=0)
    inst["unpaid"] = (inst["amount_due"] - inst["amount_paid"]).clip(lower=0)
    overdue = inst[inst["unpaid"] > 0]
    account_dpd = overdue.groupby("loan_id")["arrears_days"].max()
    loans["days_past_due"] = loans["loan_id"].map(account_dpd).fillna(0)
    total = loans["outstanding_balance"].sum()
    par30 = loans.loc[loans.days_past_due > 30, "outstanding_balance"].sum()
    npl90 = loans.loc[loans.days_past_due > 90, "outstanding_balance"].sum()
    due = inst.loc[inst.due_date <= report_date, "amount_due"].sum()
    paid = inst.loc[inst.due_date <= report_date, "amount_paid"].sum()
    summary = {
        "report_date": report_date.date().isoformat(),
        "loan_count": int(loans.loan_id.nunique()),
        "total_outstanding": float(total),
        "par30_balance": float(par30),
        "par30_ratio": float(par30 / total) if total else 0.0,
        "npl90_balance": float(npl90),
        "npl_ratio": float(npl90 / total) if total else 0.0,
        "repayment_rate": float(paid / due) if due else 0.0
    }
    return summary, loans
