Person composes Hand because inheritance means "a Person is a Hand"; composition means "a Person has 2 Hands" 

It works this way because person has 2 different hands each with its own capacity and person asks them with can_hold instead of deciding by itself

If a person has an injured hand, the code doesn't need to change; we just create that hand with a lower capacity.