Write a decorator that retries a function up to N times if it raises an exception.
Add an optional delay between retries.

```python
@retry(times=3, delay=1.0)
def unstable_api_call(): ...
```

After the last failed attempt, raise the last exception.
Sleep with `time.sleep(delay)` only between attempts, not after the last one.
