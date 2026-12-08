import yfinance as yf

ticker = yf.Ticker("AAPL")
info = ticker.info

print("Price:", info["currentPrice"])
print("Shares outstanding:", info["sharesOutstanding"])
print("Cash:", info["totalCash"])
print("Debt:", info["totalDebt"])

print()
print(ticker.cashflow.loc["Free Cash Flow"])
