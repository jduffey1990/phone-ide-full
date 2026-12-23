Talking points:
- "This stitches three idioms together: DictReader to read rows by column name,
  float() because CSV cells are strings, and a defaultdict(float) accumulator so I
  add into a new category without an existence check."
- "I iterate the reader inside the `with` block - streaming, so it'd handle a file
  too big to hold in memory just as well."
- "I return dict(totals) to drop the defaultdict's auto-create behaviour at the
  boundary; callers get an ordinary dict."
