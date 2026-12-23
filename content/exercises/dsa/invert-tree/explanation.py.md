`a, b = b, a` evaluates the whole right side before assigning anything, so `root.left, root.right = root.right, root.left` swaps without a temporary.
