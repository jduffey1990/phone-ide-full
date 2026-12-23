A URL is a structure serialized as text: scheme, host, path, `?query`, `#fragment`, in that order.
String appends only work when you know which parts are present.
Appending `?page=2` gives two question marks when a query exists, and appending `&page=2` lands inside the fragment when there is a `#`, where the server never sees it.

So parse the text into its parts, change the query as a list of key and value pairs, and serialize the parts again.
The serializer puts the fragment last and re-encodes every value, so `tea & cake` goes back out as `tea+%26+cake`.
Replacing a value in the parsed pairs keeps the key where it was; a new key goes on the end.

A blank value such as `debug=` is a real pair.
Some servers treat "present but empty" as a flag, so a merge that drops it changes behavior.

Rule of thumb: to change part of a URL, split it, edit the part, and join it.
