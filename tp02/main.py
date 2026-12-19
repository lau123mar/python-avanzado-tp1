from strength import Hand, Person, Item
if __name__ == "__main__":    
    ana = Person("Ana", 40, Hand(15), Hand(20))
    leo = Person("Leo", 25, Hand(15), Hand(20))
    result = ana.can_lift(Item("backpack", 10))
    print(result)
    assert result == "one hand"
    result = ana.can_lift(Item("suitcase", 20))
    print(result)
    assert result == "one hand"
    result = ana.can_lift(Item("box", 30))
    print(result)
    assert result == "both hands"
    result = leo.can_lift(Item("box", 30))
    print(result)
    assert result == "cannot"
    result = ana.can_lift(Item("bag", 35))
    print(result)
    assert result == "both hands"
    result = ana.can_lift(Item("fridge", 60))
    print(result)
    assert result == "cannot"
    try:
        ana.can_lift(Item("book", -1))
        assert False, "should have raised ValueError"
    except ValueError as e:
        print(f"ValueError: {e}")