from dataclasses import dataclass

@dataclass (frozen=True)
class item:
    name: str
    weight: float
@dataclass 
class hand
    capacity: float
    can_hold(weight: float) -> bool