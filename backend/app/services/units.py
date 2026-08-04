"""Unit conversion helpers (WBS 1.2.2).

Canonical storage is metric (kg, cm). These convert to/from imperial for display.
"""

KG_PER_LB = 0.45359237
CM_PER_INCH = 2.54


def kg_to_lb(kg: float) -> float:
    return kg / KG_PER_LB


def lb_to_kg(lb: float) -> float:
    return lb * KG_PER_LB


def cm_to_inch(cm: float) -> float:
    return cm / CM_PER_INCH


def inch_to_cm(inch: float) -> float:
    return inch * CM_PER_INCH


def convert_weight(value_kg: float, units: str) -> float:
    """Return a stored (kg) weight in the requested unit system."""
    return round(kg_to_lb(value_kg), 2) if units == "imperial" else round(value_kg, 2)


def convert_length(value_cm: float, units: str) -> float:
    return round(cm_to_inch(value_cm), 2) if units == "imperial" else round(value_cm, 2)
