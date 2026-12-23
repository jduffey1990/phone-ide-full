`with_connection` borrows a connection from a pool, returns `await work(conn)`, and gives the connection back.

It leaks connections: when `work` raises, or when the task running `with_connection` is cancelled, the connection never goes back.
Make sure it always goes back, and that the error or the cancellation still reaches the caller.
