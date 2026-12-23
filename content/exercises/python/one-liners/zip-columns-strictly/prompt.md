A forecast API returns hourly data as parallel lists:

```json
{"hourly": {"time": ["2025-06-01T00:00", "2025-06-01T01:00"],
            "temperature_2m": [14.2, null]}}
```

Return `[(time, temperature), ...]` pairs.
Skip hours whose temperature is `null`.
If the two lists have different lengths, the data is broken: raise `ValueError`.
