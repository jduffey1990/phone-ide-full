test("an ace counted as 11 is the highest card", () => {
  expect(blackjackHighest(["ace", "queen"])).toEqual("blackjack ace");
});

test("an ace that would bust at 11 counts as 1 and stops being highest", () => {
  expect(blackjackHighest(["four", "ace", "ten"])).toEqual("below ten");
});

test("an ace counted as 1 loses even to a six", () => {
  expect(blackjackHighest(["ace", "six", "five"])).toEqual("below six");
});

test("an ace that still fits as 11 stays on top of a low card", () => {
  expect(blackjackHighest(["ace", "six"])).toEqual("below ace");
});

test("an ace counted as 1 can complete 21 without being the highest", () => {
  expect(blackjackHighest(["ten", "jack", "ace"])).toEqual("blackjack jack");
});

test("of two aces only one counts as 11", () => {
  expect(blackjackHighest(["ace", "ace", "nine"])).toEqual("blackjack ace");
});

test("two aces alone are 12, not 22", () => {
  expect(blackjackHighest(["ace", "ace"])).toEqual("below ace");
});

test("two aces both counted as 1 cannot rescue a hand already at 20", () => {
  expect(blackjackHighest(["king", "queen", "ace", "ace"])).toEqual(
    "above king",
  );
});

test("a jack outranks a ten though both are worth 10", () => {
  expect(blackjackHighest(["ten", "jack"])).toEqual("below jack");
});

test("the highest card does not depend on the order of the hand", () => {
  expect(blackjackHighest(["jack", "ten"])).toEqual("below jack");
});

test("a queen outranks a jack", () => {
  expect(blackjackHighest(["queen", "jack"])).toEqual("below queen");
});

test("a king outranks a queen and a jack", () => {
  expect(blackjackHighest(["king", "queen", "jack"])).toEqual("above king");
});

test("a king in the middle of the hand is still the highest", () => {
  expect(blackjackHighest(["jack", "king", "queen"])).toEqual("above king");
});

test("a face card outranks every number card", () => {
  expect(blackjackHighest(["five", "six", "jack"])).toEqual("blackjack jack");
});

test("two of the same card", () => {
  expect(blackjackHighest(["ten", "ten"])).toEqual("below ten");
});

test("exactly 21 from three cards is a blackjack", () => {
  expect(blackjackHighest(["seven", "seven", "seven"])).toEqual(
    "blackjack seven",
  );
});

test("exactly 21 from five cards is a blackjack", () => {
  expect(blackjackHighest(["two", "three", "four", "two", "ten"])).toEqual(
    "blackjack ten",
  );
});

test("a total over 21 is above", () => {
  expect(blackjackHighest(["nine", "eight", "five"])).toEqual("above nine");
});

test("over 21 with cards worth 10", () => {
  expect(blackjackHighest(["four", "ten", "king"])).toEqual("above king");
});

test("a single number card", () => {
  expect(blackjackHighest(["five"])).toEqual("below five");
});

test("a single ace counts as 11", () => {
  expect(blackjackHighest(["ace"])).toEqual("below ace");
});

test("twelve aces all count as 1 and an ace is still the highest card there is", () => {
  expect(blackjackHighest(new Array(12).fill("ace"))).toEqual("below ace");
});

test("twenty-one aces make exactly 21", () => {
  expect(blackjackHighest(new Array(21).fill("ace"))).toEqual("blackjack ace");
});
