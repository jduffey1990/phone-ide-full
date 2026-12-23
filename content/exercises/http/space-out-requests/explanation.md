The limiter's state is one number: the earliest time the next request may go.

The broken version reads that number, sleeps, then updates it.
Three callers arriving together all read it before any of them updates it, because each one suspends at the sleep first.
All three compute "no wait", all three fire at once, and the API answers 429.

The fix is to claim before you sleep.
This caller's slot is the later of "now" and the next free slot, and the next free slot becomes that plus one interval, with no suspension point between the two steps.
On a single-threaded event loop that sequence cannot be interleaved, so the second caller sees the first one's reservation and takes the slot after it.
Only then does each caller sleep, for exactly the time until its own slot.

Taking the later of "now" and the stored slot is what stops idle time from being banked: after a quiet minute the next caller goes at once, but the one after still waits a full interval.

Inject the clock and the sleep, and a test can assert the exact schedule without a single real second passing.
In production use a monotonic clock, never wall-clock time, which can jump.

Rule of thumb: in a limiter, reserve the slot synchronously, then wait for it.
