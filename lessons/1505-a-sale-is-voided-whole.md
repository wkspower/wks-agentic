# L1505 — A sale is recorded with the amount the server computed and is never edited: it is voided whole, once, and stays on record

## Reason
The amount of a sale is the one fact everyone later relies on: the drawer,
the day's totals, the customer's or the pupil's account. If the form can
say it, a page left open or a request made by hand can record any amount;
so the server computes it from its own prices. If a sale can be edited,
the record no longer says what happened at the counter. A mistake is put
right by voiding the sale whole and making another: the voided sale stays
on record, marked, with the amount it had, and cannot be voided twice.

What a void gives back (stock, money to a balance), and that the canteen
voids a top-up the same way, are each product's own.

## Source
Card 7 of the steward's first queue, written by run 014
(`runs/014-separate-and-measure.md`) and ruled on 2026-11-26. The ruling,
the person's words and what they saw are in `rulings/2026-11-26-first-queue.md`,
written by the session that heard them; the sentence is the card's. That
file says it was accepted on the evidence of two products, the only two
that sell.
The instruction to write this lesson came as an automated notice that says of itself that the coordinating session wrote it, not the person; this run heard no ruling and records none (L0037).

Until this run it was the question "a sale is voided whole" in
`precedent/`: "Can a sale be changed or undone once it is recorded?" It is
no longer asked (L1506).

The label is `money`, as the card and the instruction say: it holds for a
product that sells, beside L0008.

Run 016, 2026-12-07, on a failing case: the case made each sale of two
lines, and the tool hire shop's hire is of one unit (L1602). Where a
product's surface says a sale holds one line, the two lines are two sales,
the first is the one voided and every other must stand
(`caselib.sell`). For that shop the sale is the hire and its amount the
expected charge recorded when it is made; what its void gives back is its
own L1605. The lesson's sentence is unchanged; the person has not seen
the change.

## State
common · was asked: a sale is voided whole
Accepted as common: the person, 2026-11-26, as card 7 of the steward's first queue (`rulings/2026-11-26-first-queue.md`). In the coordinating session they saw one table with a row per card, not the card as written and not this file: a row that read "A sale is recorded with the computed amount, never edited, voided whole once", "2 products", and the view "Not yet. Two is the least evidence of the seven". They said "7. ok", and then, asked whether that accepted the card or agreed to wait, chose "Accept it as common".
- pet shop: the person's answers, run 001 (8 and 9)
- school canteen: the person's answers, run 012 (8 and 10), asked again with the pet shop's answer recommended
- tool hire: the person's "Accepted" to the label `money`, run 016; its case then failed there, sending two lines in one sale to a shop whose hire is of one unit, and was widened
- hall booking: the person's "Accepted" to the label `money`, run 019; its case then failed there for the same want as that of L0008, a sale whose how many is the hours of a booking entered before it, and passed once `caselib.sell` was widened

## What would be a regression
A sale whose recorded amount came from the form; an address that takes a
change to a sale; a void that removes the sale, changes its amount or its
lines, or is taken a second time.

The case makes its sale through the product's surface ("money": "price",
"sale", "void"). That both products' prices include tax is not in the
sentence and is not measured.
