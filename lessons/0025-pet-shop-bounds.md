# L0025 — The pet shop's prices include tax, and its inputs are refused outside the table of bounds in this lesson

## Reason
L0008 says every input has a stated bound; these are the pet shop's. Prices
are entered and shown with tax included, because that is the figure on the
shelf and at the counter. All refused outside:

| Input | Bound |
|---|---|
| price | 0.01 to 99,999.99, at most two decimals, digits and one point only |
| stock, low-stock threshold | whole, 0 to 1,000,000 |
| stock adjustment | whole, not 0, result within 0 to 1,000,000 |
| quantity on a sale line | whole, 1 to 1,000 |
| lines on a sale | 1 to 20 |
| names (product, customer, pet) | 1 to 80 characters after trimming |
| phone | 0 to 30 characters |
| species | 1 to 40 characters |
| one form | 65,536 bytes |

A booking date has no row: the product takes any real day from today on.

## Source
The person, run 001, 2026-11-19 (answers 6 and 13). The numbers were the
builder's choice under answer 13; the person saw the table and kept it in
run 002, 2026-11-19 (answer 1 of 4). Until run 005 this was the second half
of L0008; split off on the person's decision of 2026-11-19, and accepted by the person the same day, from a one-line summary given in another session; the person has not read this file. The case is the bounds part of the
old case of L0008, with its three wrong variants, unchanged.

## State
local · carried by: L1502
Until run 015 a candidate, as this product's answer to the question "a table of bounds" (card 2, now L1502), asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-11-26-first-queue.md`. The rule the products share is carried as practice by L1502, whose case is general. This lesson stays in force for this product and keeps what is its alone: the pet shop's table itself, every number in it, and that its prices include tax.
- pet shop: the person's answers, run 001 (6 and 13); the table kept in run 002

## What would be a regression
A value outside the table stored, or a new input added without a row in the
table.
