import pandas as pd
from src.portfolio import calculate_portfolio_metrics

def test_portfolio_ratios():
    loans = pd.DataFrame({"loan_id":[1,2], "outstanding_balance":[100,100]})
    inst = pd.DataFrame({"loan_id":[1,2], "due_date":["2026-01-01","2026-11-20"],
                         "amount_due":[10,10], "amount_paid":[0,10]})
    summary, _ = calculate_portfolio_metrics(loans, inst, "2026-12-01")
    assert summary["par30_ratio"] == 0.5
    assert summary["npl_ratio"] == 0.5
    assert summary["repayment_rate"] == 0.5
