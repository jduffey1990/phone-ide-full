Talking points:
- "Exactly the same file skeleton as the CSV drills - `with open(...)` - I just swap
  the parser. json.load reads from the file handle and hands me real Python objects:
  the top level is a dict, 'orders' is a list of dicts."
- "Big contrast with CSV: json preserves types, so 'total' is already a float. No
  float() conversion like drill 31 needed - that str-everything behaviour is a CSV
  quirk, not a file-reading rule."
- "json.load(f) takes a file handle; json.loads(s) takes a string - drill 29 used
  loads on the HTTP response body. Same parser, pick the door that matches your input."
- "I sum with a generator expression so there's no throwaway list."
