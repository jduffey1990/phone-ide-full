A function with both `async def` and `yield` is an async generator.
Calling it runs nothing; it returns an object whose `__anext__` resumes the body until the next `yield` and then freezes the frame again, local variables and all.
`async for` calls `__anext__` once per item.

So in the solution, the body runs only as far as the consumer pulls.
After the second item of page 1 is yielded, the generator sits frozen inside `for item in batch`; page 2 is requested only when the consumer asks for item three.
When the consumer breaks out, the generator never resumes and no later page is fetched.

The stub has the same outer shape but collects into a list first, so laziness is lost: the yield happens only after the `while` loop has drained the whole API.

Rule of thumb: in a generator, yield as soon as you have something; accumulating defeats the point.
A caller who wants everything can still write `[x async for x in all_items(...)]`.
