A page needs a user, that user's posts, and some ads.
Posts need the user, but ads need nothing.

Change `load_page` so the ads load while the user and posts load, without slowing the user and posts down.
The returned dict stays the same.
