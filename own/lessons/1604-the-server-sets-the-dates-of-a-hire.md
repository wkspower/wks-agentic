# L1604 — The server sets every date of a hire

## Reason
A typed date is a typed mistake waiting: a hire dated last year is overdue
at once, and one dated next year never is. The day a tool went out, the day
it came back and the day a hire was voided are the server's clock on the
day it happened. Staff type one number, the days asked for, and the hire is
due that many days after the day out.

A hire is overdue from the day after its due day while it is out, and the
overdue list shows those and no others (its order is L1607's). Dates are
written YYYY-MM-DD.

`--today YYYY-MM-DD` starts the program as if it were that day. It is for
looking at the shop on another day and for the cases; nothing on a page
sets it.

## Source
The person's answer 2 in run 016, 2026-12-07. The question was put with a recommendation and answered, with the ten others of the round, by one typed word: "Accepted". They saw the recommendation, a few lines, and not this file (L0037).

It was asked as precedent (L1403): three products had answered that the
server sets every date and that what is due is counted in days from the
day it was entered, with an overdue list. The same was offered and taken.

## State
local · carried by: L1801
Until run 018 a candidate, as this product's answer to the question "the server sets every date", asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-12-16-second-queue.md`. What the products share, that the day something is recorded comes from the server's clock and no form asks for it, is carried as practice by L1801, whose case is general. This lesson stays in force for this product and keeps what is its alone: that a hire is due as many days after the day out as were asked for, a number staff type, and that it is overdue from the day after that while it is out. None of that is in L1801.
- tool hire: the person's answer, run 016 (answer 2), asked as precedent with three products' answer offered

## What would be a regression
A date taken from a form; a due day that is not the day out plus the
days asked for; a hire overdue on its due day, or still listed as overdue
after it came back.
