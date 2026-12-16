# L1207 — The canteen's sales page lists the latest 200 sales and an account's page its latest 200 sales and its latest 200 top-ups and pay-outs, each saying how many there are; accounts are searched by name, class or card and show the first 200 matches; the menu is shown whole; `/export.json` holds everything

## Reason
A canteen makes hundreds of sales a day; a page that lists them all is
slow by the second week. Each long list shows a bounded part and says how
many there are in all, so nobody takes the part for the whole. Accounts
are found by typing part of a name, a class or a card number, without
regard to capitals. The menu is a few dozen items and is shown whole, as
is the till. Everything ever recorded stays in `/export.json`, which is
also what the cases read.

## Source
The person, run 012, 2026-11-20: one typed word, "Accepted", to fifteen
questions asked in one round before building, each with a recommendation
(answer 13). They saw the recommendations as one or a few lines each; they
have not read this file. The account's page and the menu shown whole are the
builder's.

## State
local · carried by: L1503
Until run 015 a candidate, as this product's answer to the question "what the lists show" (card 3, now L1503), asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-11-26-first-queue.md`. The rule the products share is carried as practice by L1503, whose case is general. This lesson stays in force for this product and keeps what is its alone: which of the canteen's lists are cut (sales, an account's sales, its top-ups and pay-outs), what accounts are searched by, and that the menu is shown whole.
- school canteen: the person's answer, run 012 (answer 13), asked again with the earlier answer recommended

## What would be a regression
A list that grows without bound; a list cut short that does not say how
many there are; something recorded that is missing from `/export.json`.
