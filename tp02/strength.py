from dataclasses import dataclass

@dataclass (frozen=True)
class Item:
    name: str
    weight: float
@dataclass 
class Hand:
    capacity: float
    def can_hold(self, weight: float) -> bool:
        return weight <= self.capacity
@dataclass
class Person:
    name: str
    total_strength: float
    left: Hand
    right: Hand