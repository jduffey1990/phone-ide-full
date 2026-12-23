`https://jsonplaceholder.typicode.com/users` returns users like:

```text
{"id": 1, "name": "Leanne Graham", "username": "Bret", "email": "Sincere@april.biz",
 "address": {"street": "Kulas Light", "city": "Gwenborough"}, "phone": "..."}
```

The app's user has exactly four fields: `id` (a number), `name`, `email` and `city` (strings), with `city` lifted out of `address`.

Turn one raw user into the app's user.
If a needed field is missing, `null`, or has the wrong type, raise an error (a `ValueError` in Python) with the field's name in the message: `address.city` for the nested one, `address` when the address itself is not an object.
Anything else the API sends is dropped.

```text
Input:  the user above
Output: {"id": 1, "name": "Leanne Graham", "email": "Sincere@april.biz", "city": "Gwenborough"}

Input:  the user above with "id": "1"
Output: an error whose message contains "id"
```
