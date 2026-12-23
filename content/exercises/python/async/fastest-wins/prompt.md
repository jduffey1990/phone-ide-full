The same file lives on several mirrors.
Ask all of them at once and return the first answer.

The slower requests are wasted work: by the time `fastest` returns, every other request must have stopped.
Assume every fetch succeeds eventually.

`await fastest(["eu", "us", "ap"], fetch)` returns whichever mirror's answer arrives first.
