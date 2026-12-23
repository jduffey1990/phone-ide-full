`https://jsonplaceholder.typicode.com/users/<id>` returns a user that includes:

```text
{"name": "Leanne Graham", "email": "Sincere@april.biz",
 "company": {"name": "Romaguera-Crona", "catchPhrase": "...", "bs": "..."}}
```

This server fills in `company` for every user.
Other servers that send this shape send `"company": null` for a user without one, and some leave the key out entirely.

Return a card with three fields: `name`, `email`, and `company`, where company is the company's `name`, or `"none"` when there is no company.

```text
Input:  the user above
Output: {"name": "Leanne Graham", "email": "Sincere@april.biz", "company": "Romaguera-Crona"}

Input:  {"name": "Ada", "email": "ada@example.com", "company": null}
Output: {"name": "Ada", "email": "ada@example.com", "company": "none"}
```
