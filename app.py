import streamlit as st
from dcf import get_company_data, dcf_value_per_share, sensitivity_table

st.title("DCF Valuation Model")

ticker = st.text_input("Ticker", value="AAPL").upper()
growth = st.slider("FCF growth (%)", 0.0, 20.0, 5.0, 0.5) / 100
wacc = st.slider("WACC (%)", 5.0, 15.0, 9.0, 0.5) / 100
terminal_growth = st.slider("Terminal growth (%)", 0.0, 4.0, 2.5, 0.5) / 100

@st.cache_data(ttl=3600)
def load_company(ticker):
    return get_company_data(ticker)
try:
    company = load_company(ticker)
except Exception:
    st.error(f"Couldn't load financial data for '{ticker}'. Check the ticker and try again.")
    st.stop()

if company["last_fcf"] <= 0:
    st.warning(f"{ticker} has negative free cash flow, so a simple DCF can't value it meaningfully.")
    st.stop()


intrinsic = dcf_value_per_share(company, growth, wacc, terminal_growth)
market_cap = company["price"] * company["shares"]
st.header(company["name"])
st.caption(f"{company['sector']} · Market cap ${market_cap / 1e9:,.0f}bn")
upside = intrinsic / company["price"] - 1

col1, col2, col3 = st.columns(3)
col1.metric("Intrinsic value", f"${intrinsic:.2f}")
col2.metric("Share price", f"${company['price']:.2f}")
col3.metric("Upside / downside", f"{upside:.1%}")

wacc_range = [wacc + step / 100 for step in range(-3, 4)]
growth_range = [terminal_growth + step / 100 for step in [-1, -0.5, 0, 0.5, 1]]

table = sensitivity_table(company, growth, wacc_range, growth_range)

st.subheader("Sensitivity: value per share")
st.caption("Rows: WACC ±3%. Columns: terminal growth ±1%. n/a = terminal growth at or above WACC.")
st.dataframe(table.style.format("${:.2f}", na_rep="n/a"))
