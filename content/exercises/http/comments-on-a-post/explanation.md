A request is the expensive part: a round trip to another machine, measured in tens or hundreds of milliseconds.
Reading the decoded list a second time costs nothing by comparison.
So the count and the names are two views of the same response: its length, and one field pulled from each record.
Asking the server twice would double the latency and could even return two different snapshots if a comment landed in between.

Returning the two values as data, instead of printing them, leaves the caller free to format them however it likes.

Rule of thumb: fetch once, keep the result in a variable, and derive everything you need from it.
