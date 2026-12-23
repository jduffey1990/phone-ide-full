Talking points:
  - timedelta(days=n) with negative n walks backwards; no special case.
  - fromisoformat/isoformat are the no-format-string shortcut for YYYY-MM-DD.
    strptime(s, "%Y-%m-%d") / strftime("%Y-%m-%d") are the general form.
