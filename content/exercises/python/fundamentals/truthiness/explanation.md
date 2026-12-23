Talking points:
- "`a or b` returns a if it's truthy else b - one expression for 'value or
  fallback'."
- "The sharp edge I'd call out: it fires the fallback for ANY falsy value, so
  or_default(0, 99) gives 99. If 0/''/[] are valid, switch to `value if value
  is not None else fallback`."
