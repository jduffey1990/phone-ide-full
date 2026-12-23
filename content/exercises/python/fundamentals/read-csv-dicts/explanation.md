Talking points:
- "csv.DictReader reads the header line once and hands me a dict per row keyed by
  those headers - so I never hard-code column positions and I'm safe against
  quoted fields that contain commas, which a naive split(',') would corrupt."
- "I open inside a `with` so the file closes itself, and I pass newline='' - that's
  the documented way to hand a file to the csv module so it manages line endings."
- "list(reader) drains it eagerly while the file is still open; returning the reader
  itself would blow up later because the file would already be closed."
