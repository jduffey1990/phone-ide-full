`cards` is a blackjack hand of 1 to 21 cards, each written as a word: `"two"` to `"ten"`, `"jack"`, `"queen"`, `"king"` or `"ace"`.

Number cards are worth their number.
A jack, a queen and a king are each worth 10.
An ace is worth 11, unless that would take the hand over 21, in which case it is worth 1.
Each ace is decided separately, so a hand can hold one ace worth 11 next to others worth 1.

Return a string of two words separated by a space: the result, then the highest card.

The result is `"blackjack"` when the total is exactly 21 (with any number of cards), `"above"` when it is over 21, and `"below"` when it is under 21.

The highest card is the one that ranks highest as it was counted:

- An ace counted as 11 ranks above everything.
- An ace counted as 1 ranks below everything.
- Among the cards worth 10 the order is ten, jack, queen, king, with king the highest.
- Number cards rank by their number.

```text
Input:  cards = ["ace", "queen"]
Output: "blackjack ace"

Input:  cards = ["four", "ace", "ten"]
Output: "below ten"

Input:  cards = ["ten", "jack"]
Output: "below jack"

Input:  cards = ["king", "queen", "jack"]
Output: "above king"
```
