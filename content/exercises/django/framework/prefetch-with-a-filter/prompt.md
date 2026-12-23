With 40 tours this runs 42 queries, even though bookings are prefetched.

Make it a fixed number of queries however many tours there are.
Keep the same result: a list of tours, each with `.active_bookings`, a list of its bookings that are not cancelled, with `customer` already loaded.
