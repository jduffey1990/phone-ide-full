The decorator factory returns a decorator, which returns a wrapper that loops over the attempts.
The `return` inside `try` ends the loop on the first success.
The exception is saved in `last_exception` because the `as e` name is deleted when the `except` block ends.
The sleep is guarded with `attempt < times - 1` so the caller does not wait after the final failure.
