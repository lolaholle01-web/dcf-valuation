import streamlit as st
from dcf import get_company_data, dcf_value_per_share

st.title("DCF Valuation Model")

ticker = st.text_input("Ticker", value="AAPL").upper()
growth = st.slider("FCF growth (%)", 0.0, 20.0, 5.0, 0.5) / 100
wacc = st.slider("WACC (%)", 5.0, 15.0, 9.0, 0.5) / 100
terminal_growth = st.slider("Terminal growth (%)", 0.0, 4.0, 2.5, 0.5) / 100

company = get_company_data(ticker)
intrinsic = dcf_value_per_share(company, growth, wacc, terminal_growth)
upside = intrinsic / company["price"] - 1

col1, col2, col3 = st.columns(3)
col1.metric("Intrinsic value", f"${intrinsic:.2f}")
col2.metric("Share price", f"${company['price']:.2f}")
col3.metric("Upside / downside", f"{upside:.1%}")