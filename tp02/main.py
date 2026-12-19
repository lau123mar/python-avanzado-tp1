from strength import Hand, Person

ana = Person("Ana", 40, Hand(15), Hand(20))
print(ana.name)
print(ana.left.capacity)    # 15
print(ana.right.can_hold(20))   # True
print (ana.can_lift(("box", 10)))   # Ana can lift the box with both hands.