Talking points:
- "groupby yields (key, group) per RUN of adjacent equal items - that's why the
  repeated 'a' at the end is its own group, not merged."
- "The famous gotcha: groupby does NOT sort. If you wanted total counts you'd
  sort first or use Counter. Each group is a one-shot iterator, so I consume it
  with len(list(grp)) right away."
