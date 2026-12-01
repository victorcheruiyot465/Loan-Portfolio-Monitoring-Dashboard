from datetime import date
import streamlit as st
import pandas as pd
from src.run import demo_data
from src.portfolio import calculate_portfolio_metrics

st.set_page_config(page_title="Portfolio Monitor",page_icon="▥",layout="wide")
st.markdown("<style>.stApp{background:#10151d;color:#f2eee2}[data-testid=stSidebar]{background:#171d27}div[data-testid=stMetric]{background:#1b222d;padding:14px;border:1px solid #363c47;border-radius:10px}.stButton>button{background:#d8b75a;color:#15191f;font-weight:700}</style>",unsafe_allow_html=True)
st.title("Loan Portfolio Monitor")
st.caption("A compact view of arrears, portfolio-at-risk, and repayment performance.")
st.warning("Synthetic example records. Validate accounting definitions and reporting cut-offs before operational use.")
with st.sidebar:
    st.header("Report settings")
    report_date=st.date_input("Reporting date",value=date.today())
loans,instalments=demo_data()
summary,accounts=calculate_portfolio_metrics(loans,instalments,report_date.isoformat())
a,b,c,d=st.columns(4)
a.metric("Loans",summary["loan_count"])
b.metric("Outstanding balance",f"{summary['total_outstanding']:,.0f}")
c.metric("PAR30",f"{summary['par30_ratio']:.1%}")
d.metric("NPL90",f"{summary['npl_ratio']:.1%}")
left,right=st.columns([1,1])
with left:
    st.subheader("Risk ratios")
    st.bar_chart(pd.Series({"PAR30":summary["par30_ratio"]*100,"NPL90":summary["npl_ratio"]*100},name="Share (%)"))
with right:
    st.subheader("Repayment performance")
    st.progress(min(max(summary["repayment_rate"],0),1))
    st.write(f"**{summary['repayment_rate']:.1%}** of scheduled amount due has been paid.")
st.subheader("Account arrears")
st.dataframe(accounts,use_container_width=True,hide_index=True)
st.caption("PAR30 uses accounts more than 30 days overdue; the demo's NPL threshold is 90+ days past due.")
