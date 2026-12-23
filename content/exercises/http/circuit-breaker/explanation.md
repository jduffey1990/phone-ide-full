A breaker is a small state machine with three states, and two fields are enough to hold them: the count of failures in a row, and the time the breaker opened (empty while it is closed).

- Closed (no open time): calls go through and failures are counted.
- Open (open time set, cooldown not over): calls fail at once. The struggling service gets no traffic from you, which is often what it needs to recover, and your callers get an error in microseconds instead of waiting out a timeout.
- Half-open (open time set, cooldown over): the next call is let through as a probe.

The subtle transition is a failed probe.
The failure count is still at the threshold from before, but the breaker must not wait for `threshold` new failures: one failed probe is enough evidence, so it reopens immediately with a fresh open time.
A successful probe resets both fields.

The clock is injected because the whole behavior is about time.
With a real monotonic clock passed in production and a hand-moved clock in tests, the 9.9 versus 10.0 boundary is checked exactly.

A production breaker also lets only one probe through when many callers arrive at once, which is the same claim-before-waiting move as a rate limiter.

Rule of thumb: retries handle blips, breakers handle outages.
Use both, with the retry inside the breaker.
