`loadProfile` works, but it waits for the user before it even asks for the posts.

The two requests do not depend on each other. Change it so both are in flight at the same time.
The result stays `{ name, posts }`, the user's name and their post titles, and a failure in either one still rejects.
