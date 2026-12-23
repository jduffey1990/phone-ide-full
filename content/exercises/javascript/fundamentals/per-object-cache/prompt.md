`area(shape)` returns `shape.width * shape.height`, computing it at most once per shape object.

The shapes belong to someone else: do not add anything to them (some are frozen), and do not keep them alive after their owner is done with them.

`computeArea` is provided and counts its own calls in `computed`.
