Parse a log line into a dict.
The first four fields are date, time, level and module, separated by whitespace, and the module loses its brackets.
The message is everything after them, exactly as written.

`'2024-03-10 14:02:11 WARN [auth] token expired:  user=42'` gives
`{'date': '2024-03-10', 'time': '14:02:11', 'level': 'WARN', 'module': 'auth', 'message': 'token expired:  user=42'}`.

No regex.
