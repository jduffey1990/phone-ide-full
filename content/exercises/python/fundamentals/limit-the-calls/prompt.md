Write a decorator factory that limits how many times a function can be called.
After the limit, raise `RuntimeError`.

```python
@rate_limit(max_calls=3)
def greet(name): print(f"Hello {name}")

greet("Alice")  # ok
greet("Bob")    # ok
greet("Carol")  # ok
greet("Dan")    # RuntimeError
```
