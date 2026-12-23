A recursive fill uses one stack frame per pixel on its deepest path, and Python stops at about 1,000 frames by default.
The tests here stay small, but for a large image keep your own list of pixels to visit and pop from it in a loop.
