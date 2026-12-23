`data` is a list of daily records, at most one per day.
Each record has a `date` (a string in the form `YYYY-MM-DD`), a `timestamp` (a string) and a `value` (a number).
Some days have no record.

Given `data` and two dates `start` and `end` in the same form, return a new list with a record for every day from `start` to `end`, both included.

- Keep every record from `data` exactly as it is.
- For each day in the range with no record, add one whose `value` is `0` and whose `timestamp` is the date followed by `T05:00:00:000Z`.
- Order the result by `date`, earliest first.

`data` may arrive in any order, and it must not be changed.
Every date in `data` falls inside the range.

```text
Input:  data = [
          {"date": "2022-02-04", "timestamp": "2022-02-04T06:00:00:000Z", "value": 10},
          {"date": "2022-02-06", "timestamp": "2022-02-06T06:00:00:000Z", "value": 7}
        ], start = "2022-02-04", end = "2022-02-07"
Output: [
          {"date": "2022-02-04", "timestamp": "2022-02-04T06:00:00:000Z", "value": 10},
          {"date": "2022-02-05", "timestamp": "2022-02-05T05:00:00:000Z", "value": 0},
          {"date": "2022-02-06", "timestamp": "2022-02-06T06:00:00:000Z", "value": 7},
          {"date": "2022-02-07", "timestamp": "2022-02-07T05:00:00:000Z", "value": 0}
        ]
```
