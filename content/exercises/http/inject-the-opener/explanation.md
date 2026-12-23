A function that reaches for the network itself can only be tested against the network.
Making the side-effecting piece a parameter turns it into an ordinary input: the default is the real thing, and a test passes any callable that returns something with the same shape.
No mocking library, no patching of globals or module attributes, no real request.

A response holds an open connection until it is closed or its body has been read to the end.
One that is opened and then dropped stays open until the garbage collector gets to it.

Rule of thumb: pass in the thing that does I/O, and finish with whatever it opens before you return.
