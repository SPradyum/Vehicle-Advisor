# models.py

from dataclasses import dataclass
from typing import List, Optional

@dataclass
class UserPreferences:
    budget_min: float
    budget_max: float
    daily_km: float
    usage_type: str
    fuel_pref: List[str]
    body_pref: Optional[List[str]]
    priority: str    # Mileage / Comfort / Power / Low Maintenance
