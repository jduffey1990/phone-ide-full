Talking points:
- "I want bookings descending but name ascending. reverse=True flips the
  whole comparison, so it can't mix directions. Instead I negate the numeric
  field in a tuple key: (-bookings, name). Negation flips only that field;
  name stays ascending."
- "Python's sort is STABLE, which is what makes tuple keys reliable for
  tiebreaks - equal first elements keep their relative order, and I make the
  tiebreak explicit with the second element anyway."
- "sorted() returns a new list and leaves the input alone; I never use
  list.sort() here because it returns None and mutates in place."
