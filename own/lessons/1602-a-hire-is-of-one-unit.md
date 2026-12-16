# L1602 — A hire is of one numbered unit to one customer

## Reason
Counting tools by quantity cannot say which drill came back damaged, or
which one is still out when two customers each say they returned theirs.
So every physical tool is a unit with the number on its tag, and a hire is
of one unit to one customer: three tools are three hires.

A unit is available, out, in repair, lost or withdrawn, and only an
available one goes out. It becomes out by a hire, and comes out of that by
the hire's end: available again, in repair when it came back damaged, lost
when it did not come back (L1603). Staff move it by one click (L1504):
Repaired from in repair, Found from lost, Withdraw from available or in
repair, Back in use from withdrawn. A move from any other state is refused.

A customer who is barred gets no new hire until the bar is lifted, and what
they have out stays out and is taken back as any other. A customer has at
most 5 units out at a time.

## Source
The person's answer 5 (how stock is kept) and 9 (what is kept about a customer) in run 016, 2026-12-07. The question was put with a recommendation and answered, with the ten others of the round, by one typed word: "Accepted". They saw the recommendation, a few lines, and not this file (L0037).

Decided by the builder and not asked: the four moves of a unit and their
names, and that there is none from available to in repair (a unit found
faulty in the shop is withdrawn). That a unit number is one number whatever
its capitals is in L1606.

## State
local
- tool hire: the person's answers, run 016 (answers 5 and 9)

## What would be a regression
A hire of two units, or of a quantity; a unit that is out, in repair,
lost or withdrawn going out; a barred customer, or one with 5 units out,
given another; a unit moved from a state the move does not start from.
