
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

flows = project_cash_flows(last_fcf=100, growth_rate=0.05, years=5)
pvs = discount_cash_flows(flows, discount_rate=0.10)

print("Forecast:", flows)
print("Present Value:", pvs)
print("Sum of Present Values:", sum(pvs))

