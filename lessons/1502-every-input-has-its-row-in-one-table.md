# L1502 — Every input has a stated bound, all of them in one table in the product's own lesson, and what is outside it is refused

## Reason
An input with no bound is accepted until it breaks something later: a
price of 10^30 was stored without complaint on 2026-11-18 (L0008). A bound
that is stated in the code and nowhere else is found by the next builder
only when it refuses something. So each product has one lesson of its own
with one table, `| Input | Bound |`, and a row there for everything a
person types into; a value outside its row is refused and nothing of it is
stored.

The numbers are each product's own and do not travel with this lesson.
What travels is that the table exists, is one, is complete for what is
typed, and is enforced. An input a person types into is an `input` that is
not hidden, a radio, a checkbox or a button, or a `textarea`: a choice
from a list is bounded by its list. That reading is this run's.

L0008 says "every input has a stated bound" for products that take money.
Its line is not changed here; this lesson says it for every product with
forms.

## Source
Card 2 of the steward's first queue, written by run 014
(`runs/014-separate-and-measure.md`) and ruled on 2026-11-26. The ruling,
the person's words and what they saw are in `rulings/2026-11-26-first-queue.md`,
written by the session that heard them; the sentence is the card's, as that
file says under "As ruled".
The instruction to write this lesson came as an automated notice that says of itself that the coordinating session wrote it, not the person; this run heard no ruling and records none (L0037).

Until this run it was the question "a table of bounds" in `precedent/`:
"What may each input hold, and what is refused?" The principle is no longer
asked (L1506). The numbers still are, of every product: they are its own.

The label is `web pages`, chosen by this run: in all four products every
input a person gives arrives through a form on a page, and the case finds
the inputs by reading those forms.

**A finding of this run, for the person.** The pet shop's table (L0025) has
no row for the day of an appointment, the one thing a person types there
that the table does not speak of. Its build does bound it (a real date
written YYYY-MM-DD, not before today; seen by sending eight dates to the
build of `run/005-labels`), so the bound exists and is not stated. This
lesson's case fails on the pet shop for that and for nothing else. Neither
L0025 nor the pet shop was changed: the bound of that date is under "Not
yet decided" in `HANDOFF.md`, and deciding it is the person's.

## State
common · was asked: a table of bounds
Accepted as common: the person, 2026-11-26, as card 2 of the steward's first queue (`rulings/2026-11-26-first-queue.md`). In the coordinating session they saw one table with a row per card, not the card as written and not this file: a row that read "Every input has a stated limit, all in one table per product", "4 of 4", and the view "Yes. The numbers stay each product's own". They said "2. yes". Run 015 then found that the pet shop's table has no row for the day of an appointment; they had not been told that when they ruled.
- pet shop: the person's answers, run 001 (6 and 13); the table kept in run 002; this lesson's case failed on its build in run 015, for a typed input with no row
- school library: the person's answer, run 006 (answer 13), asked again with the pet shop's answer recommended
- school canteen: the person's answer, run 012 (answer 14), asked again with the earlier answer recommended
- maintenance requests: the person's answer, run 013 (answer 14), asked again with the earlier answer recommended

## What would be a regression
A product whose bounds are in two tables or in none; a field a person
types into that no row of the table speaks of; a value outside its row
that is stored, as it is or made to fit.

The case reads the table from the lesson the product's surface names
("bounds"), finds the typed inputs on the pages of "examples", and for
each row an input goes by sends a value inside and one outside. It does
not try every edge of every number: that is each product's own case.
