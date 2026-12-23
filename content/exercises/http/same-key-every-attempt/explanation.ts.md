There is no built-in timeout error class to catch by type, so the retry checks `err.name === "TimeoutError"`, which is the name `AbortSignal.timeout(ms)` gives the error it rejects with.
Any other error is rethrown at once: retrying is only for the case where the outcome is unknown.
