`UserCard` loads a user whenever its `userId` prop changes, with loading and error states.

Switching quickly from user 1 to user 2 can end with user 1 on screen, or with the loading text gone while user 2 is still on its way.
Make the latest `userId` always win.
The changes go in the watcher's async callback, from its first line down.
