Given a user id, make three requests to `https://jsonplaceholder.typicode.com`:

1. `/users?id=ID`, a list holding that one user.
2. `/albums?userId=ID`, the user's albums.
3. `/photos?albumId=ALBUM_ID`, the photos of the first album from step 2.

Return a pair: the list from step 1 as it arrived, then the first album with a new `photos` field.
Each photo keeps only `id`, `title`, `url` and `thumbnailUrl`.
Every user has at least one album.

```text
Input: 2
Users: [{"id": 2, "name": "Ervin"}]
Albums: [{"id": 11, "title": "first"}, {"id": 12, "title": "second"}]
Photos of album 11: [{"albumId": 11, "id": 101, "title": "p", "url": "u", "thumbnailUrl": "t"}]
Output: [[{"id": 2, "name": "Ervin"}], {"id": 11, "title": "first", "photos": [{"id": 101, "title": "p", "url": "u", "thumbnailUrl": "t"}]}]
```
