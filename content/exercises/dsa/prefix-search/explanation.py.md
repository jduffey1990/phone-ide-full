A node can be a plain dict from letter to child dict, and `node.setdefault(ch, {})` steps down, creating the child when it is missing.
The end mark can then live in the same dict under a key no letter can equal, as long as the collecting walk treats that key as a mark and not as a child.
