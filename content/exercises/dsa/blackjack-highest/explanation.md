The hand is asked two questions, and they do not use the same scale.
The total uses points, where ten, jack, queen and king are all 10.
The highest card uses rank, where those four are all different.
A solution that tracks only points cannot answer the second question: once a jack has become a 10, nothing says it beats a ten.

So give every card two numbers.
One ordered list of the twelve non-ace cards, from two up to king, does both jobs: a card's position in the list is its rank, and its points are that position plus 2, capped at 10.
Walking the hand, add the points to the total and keep the highest rank seen.

Aces are left out of that list because their place in it is not known until the hand has been totalled.
Count each ace as 1 while walking, and count how many there were.
Two aces at 11 are already 22, so at most one ace can ever be worth 11.
After the walk, promote one ace by adding 10 if the total stays at 21 or under.

Only then is the highest card decided.
If an ace was promoted, the ace is the highest card.
If not, every ace is worth 1 and ranks below the other cards, so the highest is the best rank seen in the walk.
The one exception is a hand of nothing but aces: there is no other card, so the ace is the highest by default.

One pass over at most 21 cards.

Rule of thumb: when two questions about the same items disagree on what "bigger" means, store two values per item instead of trying to recover one from the other.
