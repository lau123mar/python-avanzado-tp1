from dataclasses import dataclass

@dataclass (frozen=True)
class item:
    name: str
    weight: float
    