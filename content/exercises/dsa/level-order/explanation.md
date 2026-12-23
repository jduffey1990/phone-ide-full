A queue hands nodes back in the order they went in, so pushing a node's children as you visit it visits the tree top to bottom, left to right.
What the queue does not tell you is where one level ends and the next begins.

The trick is that at the moment you start a level, the queue holds exactly that level and nothing else.
Read its size once, pop that many nodes into one list, and push their children as you go.
The children land behind the nodes you are still draining, so they are not counted until the next round.

Each node is pushed once and popped once: O(n) time, and the queue never holds more than the widest level.
