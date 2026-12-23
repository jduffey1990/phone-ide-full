`toggleLike(posts, id, api)` flips `posts[id].liked` and adjusts its `likes` count right away, then tells the server with `api(id, liked)`, and undoes the flip if that call rejects.

Liking post 1 and then post 2 quickly, where the request for post 1 fails after the one for post 2 succeeded, leaves neither liked.
Post 2's like was saved on the server, so it must stay.

Fix the rollback.
The failed call should still reject with the server's error.
