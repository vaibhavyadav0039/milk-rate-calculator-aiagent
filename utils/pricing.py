from typing import Dict, Any


def compute_price(grade: str, analysis: Dict[str, Any]) -> float:
    """Compute realistic Indian milk procurement price per liter based on fat and SNF.
    
    Base prices (₹/liter) based on 2024 Indian dairy cooperative rates:
    Grade A: ₹38-42, Grade B: ₹34-38, Grade C: ₹28-32, Reject: ₹0
    """
    # Realistic Indian milk procurement prices (₹/liter)
    base = {"A": 40.0, "B": 36.0, "C": 30.0, "Reject": 0.0}
    price = base.get(grade, 0.0)

    fat = float(analysis.get("fat", 3.5))
    snf = float(analysis.get("snf", 8.5))

    # Fat bonus: ₹1.5 per 1% above 3.5%
    fat_bonus = max(0.0, fat - 3.5) * 1.5
    
    # SNF bonus: ₹1.0 per 1% above 8.5%
    snf_bonus = max(0.0, snf - 8.5) * 1.0

    price = price + fat_bonus + snf_bonus

    # Keep within realistic bounds
    if grade != "Reject":
        price = max(price, 25.0)   # minimum procurement price
        price = min(price, 50.0)   # maximum realistic price
    else:
        price = 0.0

    return round(price, 2)
