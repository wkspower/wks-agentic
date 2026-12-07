# L1606 — The tool hire shop's prices include tax, and its inputs are refused outside this table

## Reason
Every input a person types into has one row here, and the program refuses
what is outside it and stores nothing of it (L1502, L0008).

| Input | Bound |
|---|---|
| name of a tool or a customer | 1 to 80 characters |
| company | up to 80 characters, or empty |
| phone | 3 to 30 characters: digits, spaces and + - ( ) |
| ID shown | 1 to 40 characters |
| unit number | 1 to 12 letters and digits, and no two units have one number, whatever its capitals |
| note | up to 500 characters, or empty |
| rate a day | 0.01 to 1000.00, tax included |
| deposit | 0.00 to 5000.00 |
| days asked for | a whole number from 1 to 90 |
| search text | up to 100 characters |

An amount is digits with at most two decimals after a point: "12.50",
"12.5" and "12" are taken; "12,50", ".5", "5." and "-1" are not. Spaces
around what was typed, and runs of spaces inside it, do not count.

Two more bounds are not typed: a customer has at most 5 units out
(L1602), and how a deposit is paid is cash or card, chosen from a list.

## Source
The person's answer 10, which showed the table with nine rows in run 016, 2026-12-07. The question was put with a recommendation and answered, with the ten others of the round, by one typed word: "Accepted". They saw the recommendation, a few lines, and not this file (L0037).

Decided by the builder and not asked: the row for the company (the answer
put it with the names, and it may be empty); which characters a phone may
hold; that a unit number is one whatever its capitals; how an amount is
written.

## State
local
- tool hire: the person's answer, run 016 (answer 10)

## What would be a regression
An input a person types into with no row here; a value outside its row
that is stored, as it is or made to fit; 1.5 days taken as 1; two units
with one number in other capitals; a rate of nothing.
