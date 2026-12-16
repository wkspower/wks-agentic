# L1305 — The server sets every date: a request is due 1 day after it was reported when urgent, 7 when normal, 30 when low, and the overdue list shows open and in-progress requests past due, the most overdue first

## Reason
A date typed by a person is a date that can be wrong or flattering. The day
reported, the day due, the day closed and the day of every history row are
the server's "today"; no form field sets one.

The target is counted from the day reported and follows the priority, so
correcting the priority moves the day due and reopening does not. A request
is overdue when today is after its day due and it is open or in progress.
The overdue list orders by days overdue, most first.

The numbers 1, 7 and 30 were the builder's recommendation, marked as the
person's to confirm, and accepted with the rest.

## Source
The person, run 013, 2026-11-20: "Accepted", typed, to the sixteen recommendations asked in one round before building (answer 9). The builder's: a corrected priority moves the day due.

## State
local · carried by: L1801
Until run 018 a candidate, as this product's answer to the question "the server sets every date", asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-12-16-second-queue.md`. What the products share, that the day something is recorded comes from the server's clock and no form asks for it, is carried as practice by L1801, whose case is general. This lesson stays in force for this product and keeps what is its alone: that a request is due 1, 7 or 30 days after it was reported, by its priority, what a corrected priority and a reopening do to the day due, and the overdue list with its order. None of that is in L1801.
- maintenance requests: the person's answer, run 013 (answer 9)

## What would be a regression
A date taken from a form; a day due other than 1, 7 or 30 days after the
report; a request past due missing from the overdue list, or a done,
cancelled or not yet due one on it; the list in another order.
