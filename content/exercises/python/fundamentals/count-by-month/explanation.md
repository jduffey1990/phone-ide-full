Talking points:
  - Letters that aren't % codes ("T", "Z", "-", ":") are matched literally.
  - Filtering on dt.year == year is the Python twin of
    WHERE date_joined >= '2017-01-01' AND date_joined < '2018-01-01'.
  - strftime("%Y-%m") is the Python twin of DATE_FORMAT(date_joined, '%Y-%m').
