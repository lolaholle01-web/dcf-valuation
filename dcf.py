
import yfinance as yf

def project_cash_flows(last_fcf, growth_rate, years):
    """Forecast free cash flow for future year."""
    cash_flows = []
    fcf = last_fcf
    for year in range(1, years + 1):
        fcf = fcf * (1 + growth_rate)
        cash_flows.append(fcf)
    return cash_flows


def discount_cash_flows(cash_flows, discount_rate):
    """Convert future cash flows into today's money."""
    present_value = []
    for year, cf in enumerate(cash_flows, start=1):
        pv= cf / ((1 + discount_rate) ** year)
        present_value.append(pv)
    return present_value

def terminal_value(last_fcf, discount_rate, terminal_growth):
    """Value of all future cash flows beyond the forecast period."""
    if discount_rate <= terminal_growth:
        raise ValueError("Discount rate must be greater than terminal growth rate.")
    return last_fcf * (1 + terminal_growth) / (discount_rate - terminal_growth)

def value_per_share(enterprise_value, cash, debt, shares_outstanding):
    """Turn enterprise value into intrinsic value per share."""
    equity_value = enterprise_value + cash - debt
    return equity_value / shares_outstanding

def get_company_data(symbol):
    """download what the DCF needs for one company from Yahoo Finance"""
    ticker = yf.Ticker(symbol)
    info = ticker.info
    fcf_history = ticker.cashflow.loc["Free Cash Flow"].dropna()
    return {
        "price": info["currentPrice"], 
        "shares": info["sharesOutstanding"], 
        "cash": info["totalCash"],
        "debt": info["totalDebt"],
        "last_fcf": fcf_history.iloc[0]
    }

company = get_company_data("AAPL")

growth = 0.05
discount_rate = 0.09
terminal_growth = 0.025
years = 5

flows = project_cash_flows(company["last_fcf"], growth, years)
pvs = discount_cash_flows(flows, discount_rate)
tv = terminal_value(flows[-1], discount_rate, terminal_growth)
pv_tv = tv / (1 + discount_rate) ** years
ev = sum(pvs) + pv_tv
intrinsic = value_per_share(ev, company["cash"], company["debt"], company["shares"])
upside = intrinsic / company["price"] - 1

print(f"Last FCF: ${company['last_fcf'] / 1e9:.1f}bn")
print(f"Enterprise value: ${ev / 1e9:,.0f}bn")
print(f"Intrinsic value per share: ${intrinsic:.2f}")
print(f"Current share price: ${company['price']:.2f}")
print(f"Upside / downside: {upside:.1%}")
