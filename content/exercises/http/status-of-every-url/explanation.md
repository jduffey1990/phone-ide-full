Starting every request before waiting on any of them puts them all on the wire together, so the batch takes as long as its slowest request.
The results are collected by position, not by finish time, which is why the output lines up with the input even when the last URL answers first.

The failure handling has to sit inside each request, not around the batch.
A batch that waits for "all of these" fails as a whole the moment one of them fails, and the answers of the others are thrown away.
Wrapping each call so that it always produces a pair, `[url, status]` or `[url, null]`, means no request can fail from the batch's point of view.

Catching every kind of failure is right here because the result is a report: "could not check" is an answer.
When a failure should stop the work instead (a bug, bad credentials), catch more narrowly.

Rule of thumb: decide per item what a failure means, and convert it before the results are combined.
