"""
advisor_engine.py (FIXED)

Recommendation & cost engine for the Intelligent Vehicle Buying Advisor (Intermediate version).

This version includes:
- Hard filters: fuel preference, body preference, budget window
- Dynamic weights adjusted by user priority
- Normalized weights
- Clear scoring and 5-year ownership cost estimate
"""

from typing import Dict, Any, List
import math

# Fuel / energy price assumptions (INR)
DEFAULT_FUEL_PRICES = {
    "Petrol_per_litre": 110.0,   # INR per litre
    "Diesel_per_litre": 95.0,    # INR per litre
    "Electricity_per_kwh": 8.0,  # INR per kWh
}

# EV efficiency assumption (km per kWh)
DEFAULT_EV_EFFICIENCY_KM_PER_KWH = 6.0

# Insurance & depreciation assumptions
DEFAULT_INSURANCE_RATE = 0.03
DEFAULT_DEPRECIATION_RATE = 0.15

# Base Score weights
BASE_WEIGHTS = {
    "budget": 0.25,
    "mileage": 0.25,
    "maintenance": 0.20,
    "usage": 0.20,
    "fuel_pref": 0.10,
}


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def price_midpoint(vehicle: Dict[str, Any]) -> float:
    return (vehicle.get("price_min", 0.0) + vehicle.get("price_max", 0.0)) / 2.0


def budget_score(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> float:
    mid = price_midpoint(vehicle)
    bmin = prefs.get("budget_min", 0.0)
    bmax = prefs.get("budget_max", float("inf"))

    if bmin <= mid <= bmax:
        return 1.0

    if mid < bmin:
        diff = bmin - mid
        span = max(0.5, bmin)
        score = 1.0 - (diff / (span * 2.0))
        return clamp01(score)

    diff = mid - bmax
    span = max(0.5, bmax)
    score = 1.0 - (diff / (span * 2.0))
    return clamp01(score)


def mileage_score(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> float:
    vehicle_mpg = vehicle.get("mileage", 0)
    usage = prefs.get("usage_type", "Mixed").lower()
    daily_km = prefs.get("daily_km", 30)

    if daily_km >= 80:
        target = 18
    elif daily_km >= 50:
        target = 16
    elif daily_km >= 30:
        target = 15
    else:
        target = 14

    if vehicle.get("fuel_type") and "EV" in vehicle.get("fuel_type"):
        return 1.0

    if target <= 0:
        return 0.5
    score = vehicle_mpg / target
    return clamp01(score)


def maintenance_score(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> float:
    maint = vehicle.get("maintenance", 10000)
    min_expected = 2000.0
    max_expected = 30000.0
    score = 1.0 - ((maint - min_expected) / (max_expected - min_expected))
    return clamp01(score)


def usage_type_score(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> float:
    usage = prefs.get("usage_type", "Mixed").lower()
    body_pref = prefs.get("body_pref", None)

    power = vehicle.get("power", 3)
    comfort = vehicle.get("comfort", 3)
    body_type = vehicle.get("body_type", "").lower()

    score = 0.5

    if usage == "city":
        body_bonus = 0.1 if body_type in ("hatchback", "sedan") else -0.05
        comfort_bonus = (comfort - 3) * 0.05
        power_penalty = (5 - power) * 0.02
        score = 0.5 + body_bonus + comfort_bonus + power_penalty
    elif usage == "highway":
        body_bonus = 0.1 if body_type in ("suv", "sedan") else -0.05
        comfort_bonus = (comfort - 3) * 0.05
        power_bonus = (power - 3) * 0.05
        score = 0.4 + body_bonus + comfort_bonus + power_bonus
    else:
        score = 0.5 + (comfort - 3) * 0.03 + (power - 3) * 0.02

    if body_pref and isinstance(body_pref, (list, tuple)):
        if vehicle.get("body_type") in body_pref:
            score += 0.08
        else:
            score -= 0.03

    return clamp01(score)


def fuel_pref_score(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> float:
    user_pref = prefs.get("fuel_pref", None)
    if not user_pref:
        return 1.0
    vehicle_fuels = vehicle.get("fuel_type", [])
    if any(f in vehicle_fuels for f in user_pref):
        return 1.0
    return 0.0


def calculate_5yr_ownership_cost(vehicle: Dict[str, Any], daily_km: float,
                                 fuel_prices: Dict[str, float] = None,
                                 ev_eff_km_per_kwh: float = DEFAULT_EV_EFFICIENCY_KM_PER_KWH,
                                 insurance_rate: float = DEFAULT_INSURANCE_RATE,
                                 depreciation_rate: float = DEFAULT_DEPRECIATION_RATE) -> Dict[str, Any]:
    mid_price_lakhs = price_midpoint(vehicle)
    mid_price_inr = mid_price_lakhs * 100000.0

    fp = fuel_prices if fuel_prices is not None else DEFAULT_FUEL_PRICES

    total_km_5yr = daily_km * 365 * 5

    fuel_cost_total = 0.0
    if "EV" in vehicle.get("fuel_type", []):
        km_per_kwh = ev_eff_km_per_kwh
        kwh_needed = total_km_5yr / max(0.1, km_per_kwh)
        fuel_cost_total = kwh_needed * fp["Electricity_per_kwh"]
    else:
        if "Petrol" in vehicle.get("fuel_type", []):
            price_per_l = fp["Petrol_per_litre"]
        elif "Diesel" in vehicle.get("fuel_type", []):
            price_per_l = fp["Diesel_per_litre"]
        else:
            price_per_l = fp["Petrol_per_litre"]
        kmpl = vehicle.get("mileage", 15) or 15
        liters_needed = total_km_5yr / max(0.1, kmpl)
        fuel_cost_total = liters_needed * price_per_l

    annual_maint = vehicle.get("maintenance", 8000.0)
    maintenance_total = annual_maint * 5.0

    annual_insurance = mid_price_inr * insurance_rate
    insurance_total = annual_insurance * 5.0

    value_end = mid_price_inr * ((1.0 - depreciation_rate) ** 5)
    depreciation_loss = mid_price_inr - value_end

    total_cost = fuel_cost_total + maintenance_total + insurance_total + depreciation_loss

    def to_lakhs(x): return x / 100000.0

    return {
        "total_km_5yr": total_km_5yr,
        "fuel_cost_inr": round(fuel_cost_total, 2),
        "maintenance_total_inr": round(maintenance_total, 2),
        "insurance_total_inr": round(insurance_total, 2),
        "depreciation_loss_inr": round(depreciation_loss, 2),
        "total_cost_inr": round(total_cost, 2),
        "fuel_cost_lakhs": round(to_lakhs(fuel_cost_total), 3),
        "maintenance_lakhs": round(to_lakhs(maintenance_total), 3),
        "insurance_lakhs": round(to_lakhs(insurance_total), 3),
        "depreciation_lakhs": round(to_lakhs(depreciation_loss), 3),
        "total_cost_lakhs": round(to_lakhs(total_cost), 3),
    }


def explain_component_scores(comp_scores: Dict[str, float]) -> str:
    lines = []
    for k, v in comp_scores.items():
        pct = int(round(v * 100))
        lines.append(f"{k.capitalize()}: {pct}%")
    return " | ".join(lines)


def score_vehicle(vehicle: Dict[str, Any], prefs: Dict[str, Any]) -> Dict[str, Any]:
    b_score = budget_score(vehicle, prefs)
    m_score = mileage_score(vehicle, prefs)
    maint_score = maintenance_score(vehicle, prefs)
    u_score = usage_type_score(vehicle, prefs)
    f_score = fuel_pref_score(vehicle, prefs)

    comp = {
        "budget": b_score,
        "mileage": m_score,
        "maintenance": maint_score,
        "usage": u_score,
        "fuel_pref": f_score,
    }

    # Dynamic weights depending on user priority
    priority = prefs.get("priority", "Mileage")
    dynamic_weights = BASE_WEIGHTS.copy()

    if priority == "Mileage":
        dynamic_weights["mileage"] = dynamic_weights.get("mileage", 0.0) + 0.20
    elif priority == "Power":
        # boost 'usage' (power/comfort) a bit
        dynamic_weights["usage"] = dynamic_weights.get("usage", 0.0) + 0.20
    elif priority == "Comfort":
        dynamic_weights["usage"] = dynamic_weights.get("usage", 0.0) + 0.20
    elif priority == "Low Maintenance":
        dynamic_weights["maintenance"] = dynamic_weights.get("maintenance", 0.0) + 0.20

    # Normalize weights
    total_w = sum(dynamic_weights.values())
    for k in dynamic_weights:
        dynamic_weights[k] = dynamic_weights[k] / total_w if total_w > 0 else 0.0

    # Compute final weighted score
    final = 0.0
    for k, w in dynamic_weights.items():
        final += comp.get(k, 0.0) * w
    final = clamp01(final)

    daily_km = prefs.get("daily_km", 30)
    cost = calculate_5yr_ownership_cost(vehicle, daily_km)

    explanation = explain_component_scores(comp)

    return {
        "score": round(final * 100, 1),
        "components": comp,
        "explanation": explanation,
        "cost_estimate": cost,
    }


def recommend_top_n(vehicles: Dict[str, Dict[str, Any]], prefs: Dict[str, Any], n: int = 5) -> List[Dict[str, Any]]:
    results = []

    for name, v in vehicles.items():
        # ----- Hard Fuel Filter -----
        user_fuel_pref = prefs.get("fuel_pref", [])
        if user_fuel_pref:
            # user_fuel_pref is a list of fuel strings
            if not any(f in v.get("fuel_type", []) for f in user_fuel_pref):
                continue

        # ----- Hard Body Type Filter -----
        body_pref = prefs.get("body_pref", [])
        if body_pref:
            # body_pref is a list; if it contains "Any" treat as no filter
            if "Any" not in body_pref:
                if v.get("body_type") not in body_pref:
                    continue

        # ----- Hard Budget Filter -----
        mid_price = (v.get("price_min", 0.0) + v.get("price_max", 0.0)) / 2.0
        bmin = prefs.get("budget_min", 0.0)
        bmax = prefs.get("budget_max", float("inf"))
        # allow slight tolerance of 1 lakh either side
        if mid_price < (bmin - 1.0) or mid_price > (bmax + 1.0):
            continue

        # Score the vehicle
        r = score_vehicle(v, prefs)
        r["vehicle_name"] = name
        results.append(r)

    results.sort(key=lambda x: (-x["score"], x["cost_estimate"]["total_cost_lakhs"]))
    return results[:n]


# Quick test when running directly
if __name__ == "__main__":
    from vehicle_data import vehicles
    sample_prefs = {
        "budget_min": 5.0,
        "budget_max": 15.0,
        "daily_km": 40,
        "usage_type": "City",
        "fuel_pref": ["Petrol", "EV"],
        "body_pref": ["SUV", "Hatchback"],
        "priority": "Mileage",
    }
    recs = recommend_top_n(vehicles, sample_prefs, n=7)
    for r in recs:
        print(f"{r['vehicle_name']} -> Score: {r['score']}% | Cost(5yr): {r['cost_estimate']['total_cost_lakhs']} L")
        print("  ", r["explanation"])
