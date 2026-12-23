A burst of edits arrives as a list of changes, each a record with an `id` and a `value`, both strings.
Return one change per id: its latest value, in the order each id was first changed.

```text
Input:  [{"id": "a", "value": "1"}, {"id": "b", "value": "1"}, {"id": "a", "value": "2"}]
Output: [{"id": "a", "value": "2"}, {"id": "b", "value": "1"}]

Input:  [{"id": "10", "value": "x"}, {"id": "2", "value": "y"}, {"id": "10", "value": "z"}]
Output: [{"id": "10", "value": "z"}, {"id": "2", "value": "y"}]

Input:  []
Output: []
```
