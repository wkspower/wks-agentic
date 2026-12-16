# L0012 — What a person does in the forms is checked in a real browser, and a missing browser fails

## Reason
The cases over HTTP send the fields they choose. They cannot see that a form
sends different ones, that a control comes preselected, or that a refusal is
shown without its reason. Only loading the page and using it can. Nothing is
chosen for the person in advance on a form that records money or a booking.

## Source
The wizardly-cerf run, 2026-11-18: a customer was preselected on the sale
form and every check passed. The person, run 001, 2026-11-19 (answer 14).
Accepted by the person on 2026-11-19 (run 005), from a one-line summary of this lesson given in another session; the person has not read this file.

The case was made general in run 006, 2026-11-20, when the school library
chose this label; what it needs to know of a product is in its surface, `own/surface.json` (L0024, L1701).

## State
common
Accepted as common: the person, 2026-11-26, as card 6 of the steward's first queue (`rulings/2026-11-26-first-queue.md`). They saw one table row in the coordinating session that named the eight lessons of practice only as "cross-site refused, real browser, narrow lists as cards, whole cents, and so on", with "2 to 4 products each" as the evidence and the coordinating session's view "Yes"; they had not read this file. They said "6. ok".
- pet shop: a customer preselected on the sale form in the wizardly-cerf run; the person's answer, run 001 (answer 14)
- school library: the person's "Ok" to this label, offered with the lessons it brings, run 006
- school canteen: the person's "Accepted" to this label, offered with the lessons it brings, run 012
- maintenance requests: the person's "Accepted" to this label, offered with the lessons it brings, run 013

## What would be a regression
The browser case skipping instead of failing when there is no browser, or a
select or radio on the sale or appointment form arriving with a choice made.
