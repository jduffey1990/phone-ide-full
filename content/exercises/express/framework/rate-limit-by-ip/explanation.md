The limiter's state is a Map from client to `{ start, count }`, living in the closure that the factory returns.
Each request reads the clock once, starts a fresh window when there is none or the old one has ended, counts itself, and compares.
Once over the limit, the time left is `start + windowMs - now`; `Retry-After` is in whole seconds, and rounding down would invite a retry that is still too early.

`req.ip` is the socket address, which behind a load balancer is the load balancer.
Express needs `app.set("trust proxy", ...)` to read the client from `X-Forwarded-For`, and trusting that header without a proxy in front lets anyone pick their own IP.

The state also lives in one process.
With several instances, or Lambda (where each concurrent execution has its own memory), each counts separately; real limiters keep the counters in Redis or push limiting to the edge, like API Gateway's throttling and usage plans.

Rule of thumb: limit as early as you can (the edge first), key on something the client cannot forge, and always send `Retry-After` with a 429.
In Hapi, `hapi-rate-limit` does this as a plugin on `onPreAuth`.
