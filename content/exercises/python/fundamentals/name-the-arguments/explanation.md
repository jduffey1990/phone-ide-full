When Python binds a call, positional arguments fill parameters left to right, and it stops at the `*`.
Anything after the `*` can only be filled by a keyword, so a third positional argument has no slot and the call raises `TypeError: takes 1 positional argument but 3 were given`.
`*args` has the same effect while also collecting extras; a bare `*` collects nothing.

The mirror is `/` (3.8+): parameters before it are positional-only, which lets you rename them later without breaking callers.

Rule of thumb: when two parameters share a type and a swap would be a silent bug, make them keyword-only.
