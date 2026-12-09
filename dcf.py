import pandas as pd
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
        "name": info.get("longName", symbol),
        "sector": info.get("sector", "Unknown sector"),
        "price": info["currentPrice"], 
        "shares": info["sharesOutstanding"], 
        "cash": info["totalCash"],
        "debt": info["totalDebt"],
        "last_fcf": fcf_history.iloc[0]
    }

def dcf_value_per_share(company, growth, discount_rate, terminal_growth, years=5):
    """Run the full DCF and return intrinsic value per share"""
    flows = project_cash_flows(company["last_fcf"], growth, years)
    pvs = discount_cash_flows(flows, discount_rate)
    tvs = terminal_value(flows[-1], discount_rate, terminal_growth)
    pv_tv = tvs / (1 + discount_rate) ** years
    ev = sum(pvs) + pv_tv
    return value_per_share(ev, company["cash"], company["debt"], company["shares"])

def sensitivity_table(company, growth, discount_rates, terminal_growths):
    """Value per share for every combination of discount rate and terminal growth."""
    table = {}
    for g in terminal_growths:
        column = []
        for r in discount_rates:
            try: 
                column.append(dcf_value_per_share(company, growth, r, g))
            except ValueError:
                column.append(None)
        table[f"g={g:.1%}"] = column 
    return pd.DataFrame(table, index=[f"r={r:.1%}" for r in discount_rates])

if __name__ == "__main__":
    company = get_company_data("AAPL")
    intrinsic = dcf_value_per_share(company, growth=0.05, discount_rate=0.09, terminal_growth=0.025)
    upside = intrinsic / company["price"] - 1
    print(f"Intrinsic value per share: ${intrinsic:.2f}")
    print(f"Current share price: ${company['price']:.2f}")
    print(f"Upside / downside: {upside:.1%}")

    table = sensitivity_table(
    company,
    growth=0.05,
    discount_rates=[0.08, 0.085, 0.09, 0.095, 0.10],
    terminal_growths=[0.015, 0.02, 0.025, 0.03, 0.035],)

    print()
    print("Value per share (rows: discount rate, columns: terminal growth)")
    print(table.round(2))

    










