Talking points:
- "A naive {v: k} swap drops every key after the first collision, so values map
  to LISTS of keys instead."
- "setdefault(value, []).append(key) creates the bucket on first sight and
  appends thereafter. Sorting the source keys first makes each bucket come out
  ordered, so no separate sort pass."
