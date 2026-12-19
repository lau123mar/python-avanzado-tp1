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
    def can_lift(self, item: Item) -> str:
        if item.weight < 0:
            raise ValueError("weight cannot be negative")
        if self.total_strength < item.weight:
            return "cannot"
        if self.left.can_hold(item.weight) or self.right.can_hold(item.weight):
            return "one hand"
        if self.left.capacity + self.right.capacity >= item.weight:
            return "both hands"
        return "cannot"