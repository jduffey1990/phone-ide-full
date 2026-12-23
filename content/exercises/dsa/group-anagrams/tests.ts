const _anyOrder = (groups: string[][]) =>
  Array.isArray(groups)
    ? groups
        .map((group) => [...group].sort())
        .sort((a, b) => (JSON.stringify(a) < JSON.stringify(b) ? -1 : 1))
    : groups;

test("six words fall into three groups", () => {
  const result = groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]);
  expect(_anyOrder(result)).toEqual([
    ["ate", "eat", "tea"],
    ["bat"],
    ["nat", "tan"],
  ]);
});

test("no words means no groups", () => {
  expect(_anyOrder(groupAnagrams([]))).toEqual([]);
});

test("the empty string is its own group", () => {
  expect(_anyOrder(groupAnagrams([""]))).toEqual([[""]]);
});

test("a single word is a group of one", () => {
  expect(_anyOrder(groupAnagrams(["a"]))).toEqual([["a"]]);
});

test("words with no anagram partner are separate groups", () => {
  expect(_anyOrder(groupAnagrams(["abc", "def"]))).toEqual([["abc"], ["def"]]);
});

test("a repeated word appears in its group each time", () => {
  expect(_anyOrder(groupAnagrams(["ab", "ba", "ab"]))).toEqual([
    ["ab", "ab", "ba"],
  ]);
});

test("same letters with different counts are different groups: aab and abb", () => {
  const result = groupAnagrams(["aab", "aba", "abb"]);
  expect(_anyOrder(result)).toEqual([["aab", "aba"], ["abb"]]);
});

test("a word is not grouped with a longer word that contains its letters", () => {
  const result = groupAnagrams(["ab", "ba", "abc", "cab", "bca", "x"]);
  expect(_anyOrder(result)).toEqual([
    ["ab", "ba"],
    ["abc", "bca", "cab"],
    ["x"],
  ]);
});

test("two empty strings share a group", () => {
  expect(_anyOrder(groupAnagrams(["", "", "b"]))).toEqual([["", ""], ["b"]]);
});
