A request can only be sent once its URL exists.
The users URL and the albums URL are built from the input alone, so both are known before anything is sent.
The photos URL contains an album id, and that id is a value inside the albums response.
Until that response has arrived and been decoded, the third URL cannot be written down, so the third request is forced to come after the second.

This is a dependency in the data, not a choice of style.
The first two requests do not depend on each other and could be in flight together, but no amount of concurrency lets the third start early.
Guessing the album id, or asking for the photos of every album to be safe, trades one cheap wait for wrong or wasted requests.

Rule of thumb: draw which response feeds which URL, and the arrows are the order you must keep.
