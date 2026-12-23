`guides.manager_id` points at each guide's manager.

List everyone who reports to Omar, directly or through any chain of managers, with how many levels below Omar they are (direct reports are `1`).

Columns: `name`, `depth`, ordered by `depth`, then `name`.

Tables:

- `guides(id, name, manager_id)`
