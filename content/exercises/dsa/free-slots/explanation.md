After sorting by start time, a single cursor tracks "busy until": the latest end of any meeting seen so far, starting at the beginning of the day.
For each meeting, if it starts after the cursor, the stretch between them is free; then the cursor moves to the meeting's end, but only if that is later.

That "only if later" is the whole trick: the cursor takes the larger of itself and the meeting's end.
Setting the cursor to the current meeting's end instead breaks on nesting: after `[540, 700]`, the short `[560, 580]` would pull the cursor back to 580, and a phantom free slot `[580, 700]` appears in the middle of the long meeting.
The same rule handles a meeting that ended before the day began, which must not drag the cursor back before the day's start.

Requiring the meeting to start strictly after the cursor is what keeps back-to-back meetings from producing a zero-length slot `[600, 600]`.
Clipping happens naturally: the cursor starts at the day's start, a meeting starting at or after the day's end stops the loop, and the last slot ends at the day's end, if the cursor has not already reached it.

Rule of thumb: almost every interval problem (merge, insert, gaps, meeting rooms) is sort by start, then sweep with the furthest end so far.
