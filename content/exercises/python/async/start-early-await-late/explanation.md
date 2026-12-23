`asyncio.create_task(fetch_ads())` wraps the coroutine in a Task and puts it on the loop's ready queue.
It does not run yet: it gets its first step at the next point where the current task yields, which here is inside `fetch_user`.
From then on the loop alternates between the two whenever either one waits.

`await ads_task` at the end either returns the stored result at once (ads finished early) or suspends until they finish.

`gather(fetch_ads(), user_then_posts())` would also work, but needs a helper coroutine for the dependent chain.
A task lets the code read top to bottom in dependency order.

One gap remains: if `fetch_user` raises, `ads_task` keeps running with nobody waiting for it.
`asyncio.TaskGroup` closes that gap by cancelling its tasks when the block fails.

Rule of thumb: start what does not depend on anything first, await the chain, collect the side work last.
