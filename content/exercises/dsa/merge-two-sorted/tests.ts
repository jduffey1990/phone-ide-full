function _build(values: number[]): ListNode | null {
  let head: ListNode | null = null;
  for (let i = values.length - 1; i >= 0; i--) head = new ListNode(values[i], head);
  return head;
}

function _nodes(head: ListNode | null): ListNode[] {
  const out: ListNode[] = [];
  for (let node = head; node; node = node.next) out.push(node);
  return out;
}

const _values = (head: ListNode | null) => _nodes(head).map((n) => n.val);

test("values come out sorted", () => {
  expect(_values(merge(_build([1, 3, 5]), _build([2, 3, 4])))).toEqual([1, 2, 3, 3, 4, 5]);
});

test("the result is made of the original nodes", () => {
  const a = _build([1, 4]);
  const b = _build([2, 3]);
  const originals = [..._nodes(a), ..._nodes(b)];
  const result = _nodes(merge(a, b));
  expect(result).toHaveLength(4);
  expect(result.every((n) => originals.includes(n))).toBe(true);
});

test("on a tie, a's node comes first", () => {
  const a = _build([2, 2]);
  const b = _build([2]);
  const fromA = _nodes(a);
  const result = _nodes(merge(a, b));
  expect(result.map((n) => (fromA.includes(n) ? "a" : "b"))).toEqual(["a", "a", "b"]);
});

test("when one list runs out, the rest of the other follows", () => {
  expect(_values(merge(_build([1, 2]), _build([3, 4, 5, 6])))).toEqual([1, 2, 3, 4, 5, 6]);
});

test("an empty a gives back b", () => {
  expect(_values(merge(null, _build([1, 2])))).toEqual([1, 2]);
});

test("an empty b gives back a", () => {
  expect(_values(merge(_build([1, 2]), null))).toEqual([1, 2]);
});

test("two empty lists merge to an empty list", () => {
  expect(merge(null, null)).toBe(null);
});

test("two lists of 5,000 nodes", () => {
  const evens = Array.from({ length: 5000 }, (_, i) => i * 2);
  const odds = Array.from({ length: 5000 }, (_, i) => i * 2 + 1);
  const all = Array.from({ length: 10000 }, (_, i) => i);
  expect(_values(merge(_build(evens), _build(odds)))).toEqual(all);
});
