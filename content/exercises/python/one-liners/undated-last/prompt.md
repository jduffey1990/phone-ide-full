Sort tasks by `due` (an ISO date string) with the earliest first.
Tasks with `due` set to `None` go after all dated tasks, in their original order.

`[{'due': None}, {'due': '2025-02-01'}, {'due': '2025-01-15'}]` sorts as `'2025-01-15'`, `'2025-02-01'`, `None`.

One line.
