def project_cash_flows(last_fcf, growth_rate, years):
    """Forecast free cash flow for future year."""
    cash_flows = []
    fcf = last_fcf
    for year in range(1, years + 1):
        fcf = fcf * (1 + growth_rate)
        cash_flows.append(fcf)
    return cash_flows

flows = project_cash_flows(last_fcf=100, growth_rate=0.05, years=5)
print(flows)

