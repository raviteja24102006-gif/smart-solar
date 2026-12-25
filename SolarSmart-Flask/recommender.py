def number(data, key, low=0):
    value = float(data.get(key, 0))
    if value < low: raise ValueError(f"{key.replace('_', ' ').title()} must be at least {low}.")
    return value

def recommend(data):
    bill = number(data, "monthly_bill", 0)
    consumption = number(data, "monthly_consumption", 0)
    roof = number(data, "roof_area", 1)
    sun = number(data, "sunlight", 2)
    budget = number(data, "budget", 10000)
    rate = 7.0
    monthly_units = consumption or (bill / rate)
    demand_kw = monthly_units / (30 * sun * .78)
    roof_limit = roof / 9.5  # about 100 sq ft per kW
    capacity = max(1, min(round(demand_kw * 2) / 2, roof_limit, 10))
    backup = data.get("backup_need", "no") == "yes"
    reliability = data.get("grid_reliability", "good")
    panel = "Monocrystalline (TOPCon preferred)" if roof < 350 or sun < 4 else "Monocrystalline or high-efficiency polycrystalline"
    system = "Hybrid" if backup or reliability == "poor" else "On-grid"
    battery = "Lithium battery bank sized after a load audit" if system == "Hybrid" else "Not required for an on-grid system"
    annual_generation = round(capacity * sun * 365 * .78)
    gross_cost = round(capacity * (85000 if system == "Hybrid" else 65000))
    subsidy = 0
    if system == "On-grid":
        subsidy = 30000 * min(capacity, 2) + 18000 * max(0, min(capacity, 3) - 2)
    net_cost = max(0, gross_cost - subsidy)
    annual_savings = round(min(annual_generation, monthly_units * 12) * rate)
    return {"capacity_kw": capacity, "panel_type": panel, "system_type": system, "inverter_battery": battery,
            "annual_generation_kwh": annual_generation, "monthly_generation_kwh": round(annual_generation / 12),
            "estimated_gross_cost": gross_cost, "indicative_central_subsidy": round(subsidy), "estimated_net_cost": net_cost,
            "annual_savings": annual_savings, "payback_years": round(net_cost / annual_savings, 1) if annual_savings else None,
            "notes": ["Indicative estimate only; electricity tariffs, shading, structural work, battery size and state/DISCOM rules affect results.", "Obtain a site survey and confirm subsidy eligibility on the official portal before purchase."]}
