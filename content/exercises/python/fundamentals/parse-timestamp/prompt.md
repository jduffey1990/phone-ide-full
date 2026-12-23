Parse a timestamp from multiple formats and return an ISO string.

Try ISO format first (most common), including a trailing `Z`.
Then try the US format `MM/DD/YYYY HH:MM AM/PM`.
Return `None` if the value is empty or matches neither.

```python
parse_timestamp("2025-01-15T10:30:00Z")   # '2025-01-15T10:30:00+00:00'
parse_timestamp("01/15/2025 02:05 PM")   # '2025-01-15T14:05:00'
```
