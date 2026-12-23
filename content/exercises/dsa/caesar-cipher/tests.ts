test("each letter moves forward by the shift", () => {
  expect(caesarCipher("abc", 1)).toEqual("bcd");
});

test("case is kept, and punctuation and spaces stay put", () => {
  expect(caesarCipher("Hello, World!", 3)).toEqual("Khoor, Zruog!");
});

test("going past z wraps around to a", () => {
  expect(caesarCipher("xyz", 3)).toEqual("abc");
});

test("each case wraps within its own alphabet", () => {
  expect(caesarCipher("Zz", 1)).toEqual("Aa");
});

test("a negative shift moves letters backward", () => {
  expect(caesarCipher("bcd", -1)).toEqual("abc");
});

test("a negative shift wraps past a back to z", () => {
  expect(caesarCipher("abc", -1)).toEqual("zab");
});

test("a negative shift larger than the alphabet still wraps", () => {
  expect(caesarCipher("ABC", -27)).toEqual("ZAB");
});

test("a shift of 0 changes nothing", () => {
  expect(caesarCipher("abc", 0)).toEqual("abc");
});

test("a shift of 26 is a full circle", () => {
  expect(caesarCipher("abc", 26)).toEqual("abc");
});

test("a shift of 27 is the same as a shift of 1", () => {
  expect(caesarCipher("abc", 27)).toEqual("bcd");
});

test("a shift of 1000 lands where 1000 mod 26 does", () => {
  expect(caesarCipher("a", 1000)).toEqual("m");
});

test("a shift of -1000 wraps the same way in the other direction", () => {
  expect(caesarCipher("a", -1000)).toEqual("o");
});

test("a shift of a billion", () => {
  expect(caesarCipher("a", 1000000000)).toEqual("m");
});

test("a shift of 13 applied twice is the original", () => {
  expect(caesarCipher("The Quick Brown Fox", 13)).toEqual(
    "Gur Dhvpx Oebja Sbk",
  );
});

test("digits and punctuation are left alone", () => {
  expect(caesarCipher("123 !?", 7)).toEqual("123 !?");
});

test("the characters right next to the letters in the character table are left alone", () => {
  expect(caesarCipher("[`{@", 4)).toEqual("[`{@");
});

test("a letter outside A-Z and a-z is left alone", () => {
  expect(caesarCipher("café", 1)).toEqual("dbgé");
});

test("an empty string gives an empty string", () => {
  expect(caesarCipher("", 5)).toEqual("");
});

test("100,000 characters", () => {
  expect(caesarCipher("az".repeat(50000), 1)).toEqual("ba".repeat(50000));
});
