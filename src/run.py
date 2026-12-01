from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
from .portfolio import calculate_portfolio_metrics

def demo_data():
    loans = pd.DataFrame({
        "loan_id": [101, 102, 103, 104],
        "borrower_id": [1, 2, 3, 4],
        "outstanding_balance": [120000, 80000, 150000, 50000]
    })
    inst = pd.DataFrame({
        "loan_id": [101, 102, 103, 104],
        "due_date": ["2026-10-01", "2026-11-10", "2026-06-01", "2026-11-20"],
        "amount_due": [10000, 8000, 15000, 5000],
        "amount_paid": [10000, 4000, 0, 5000]
    })
    return loans, inst

def main():
    Path("artifacts").mkdir(exist_ok=True)
    loans, inst = demo_data()
    summary, accounts = calculate_portfolio_metrics(loans, inst, "2026-12-01")
    Path("artifacts/portfolio_summary.json").write_text(json.dumps(summary, indent=2))
    accounts.to_csv("artifacts/account_arrears.csv", index=False)
    labels = ["PAR30", "NPL90"]
    values = [summary["par30_ratio"]*100, summary["npl_ratio"]*100]
    plt.bar(labels, values)
    plt.ylabel("Share of outstanding balance (%)")
    plt.title("Portfolio risk indicators — synthetic example")
    plt.tight_layout()
    plt.savefig("artifacts/portfolio_risk.png", dpi=150)
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
