Each retry is a bet that the failure was temporary.
Doubling the wait spreads the bets out: if a server is overloaded, clients that back off exponentially stop hammering it, which is often what lets it recover.
The cap keeps the worst wait bounded so a long outage does not turn into a ten-minute sleep.

Three details make the difference between a retry loop and a good one:

- Only `Transient` is retried. A `ValueError` from bad input fails the same way every time, so retrying it just multiplies the latency of a bug.
- No sleep after the final failure. That wait cannot help anything and only delays the error.
- The last error is re-raised with a bare `raise`, so the caller sees the real exception and its traceback, not a wrapper.

Injecting `sleep` keeps the test instant and lets it assert the exact schedule.
In production, add jitter (a random fraction of each wait) so many clients that failed together do not retry together.

Rule of thumb: retry what can change, back off exponentially, cap the wait, cap the attempts.
