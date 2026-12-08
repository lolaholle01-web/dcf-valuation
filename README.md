# DCF Valuation Model

A discounted cash flow (DCF) calculator that estimates the intrinsic value per share of a public company using live data.

## What it does
- Pulls a company's financial data from Yahoo Finance
- Forecasts free cash flow over a 5-year period using a growth rate
- Outputs the intrinsic value per share, compares it with the current share price, and shows a sensitivity table

## Method
The model forecasts the company's free cash flow over a 5-year forecast period and discounts it back using the weighted average cost of capital (WACC). It then calculates the terminal value using the Gordon growth model and adds the present values together to get the enterprise value. To get to equity value, it adds the company's cash and subtracts its debt, then divides by shares outstanding to get the intrinsic value per share.

## Example: Apple (AAPL)
Run on 8 December 2026. Base case: 5% FCF growth, 9% WACC, 2.5% terminal growth.

```
Intrinsic value per share: $161.77
Current share price: $354.05
Upside / downside: -54.3%

Value per share (rows: discount rate, columns: terminal growth)
         g=1.5%  g=2.0%  g=2.5%  g=3.0%  g=3.5%
r=8.0%   167.44  178.70  192.01  207.98  227.50
r=8.5%   155.10  164.58  175.63  188.69  204.37
r=9.0%   144.41  152.47  161.77  172.62  185.45
r=9.5%   135.05  141.98  149.89  159.03  169.68
r=10.0%  126.80  132.80  139.60  147.38  156.34
```

At the base case (9.0% discount rate, 2.5% terminal growth), the intrinsic value is $161.77 per share, 54% below the current share price of $354.05. No combination in the sensitivity table comes close to the market price: the highest value is $227.50, at an 8.0% discount rate and 3.5% terminal growth. This suggests the market is pricing in much faster free cash flow growth than the 5% assumed here, for example from the growing share of high-margin Services (around 76% gross margin versus 37% for products) and ongoing share buybacks, which this model does not capture. The market price also implies a trailing P/E of around 38×, roughly double Apple's long-term median of about 19×, so part of the gap may reflect the market valuing Apple well above its historical norm.

## How to run
Requires Python 3.

```
git clone https://github.com/lolaholle01-web/dcf-valuation.git
cd dcf-valuation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python dcf.py
```

To value a different company, change the ticker in `dcf.py` (for example `"AAPL"` to `"MSFT"`). The assumptions (FCF growth, discount rate, terminal growth) are set at the bottom of the same file.

## Assumptions and limitations
- **Constant growth:** free cash flow grows at a single rate for 5 years, which may differ from the company's recent growth.
- **Terminal value dominates:** in the Apple example the terminal value is roughly 70% of enterprise value, so results are highly sensitive to terminal growth and the discount rate (see the sensitivity table).
- **WACC is an input:** the discount rate is assumed, not calculated from cost of equity and debt.
- **Single base year:** the forecast starts from the latest year's FCF, so one unusual year affects the whole valuation.
- **Fixed share count:** share buybacks are not modelled, which understates per-share value for companies that repurchase heavily.
- **Stock-based compensation:** not deducted from free cash flow, which may overstate cash available to shareholders.
- **Data source:** Yahoo Finance data is unofficial and may differ from company filings (e.g. cash may exclude long-term investments).