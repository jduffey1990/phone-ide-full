An API allows a fixed number of requests per second, so every request first waits its turn on a shared spacer.

Write the spacer's wait: it returns once the caller may send, and no two callers may send less than one interval apart, where the interval is one second divided by the allowed rate.

Many callers can be waiting at once.
At 2 requests per second, three callers arriving together at time 0 get the slots 0, 0.5 and 1.0 seconds.
A caller who arrives after the last slot has passed goes at once, and unused time is not saved up for later callers.

Read the current time from the clock function and wait with the sleep function, both handed to the spacer when it is built.
Both work in seconds in Python, and in milliseconds in TypeScript and JavaScript.
