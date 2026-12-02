# L1503 — A list that only grows shows its latest 200 and says how many there are; a search shows the first 200 matches and says how many; what is still open is shown in full; `/export.json` holds everything

## Reason
A page that lists every sale ever made gets slower each day and is read
only at its top. A page cut at 200 that does not say so is read as the
whole. So a list that only grows shows its latest 200 and the number there
are; a search shows the first 200 that match and the number that match;
what is still open (a book out, a request not closed) is work to be done
and is never cut; and the whole record is one address away, in
`/export.json`.

Which lists a product has, in what order, and what a search looks in are
its own. A product with no search, or with nothing that is opened and
later closed, says so in its surface; the pet shop has neither.

The number 200 has not met a real business's volume. The rulings file says
the person was told so.

## Source
Card 3 of the steward's first queue, written by run 014
(`runs/014-separate-and-measure.md`) and ruled on 2026-11-26. The ruling,
the person's words and what they saw are in `rulings/2026-11-26-first-queue.md`,
written by the session that heard them; the sentence is the card's, 200
included, as that file says under "As ruled".
The instruction to write this lesson came as an automated notice that says of itself that the coordinating session wrote it, not the person; this run heard no ruling and records none (L0037).

Until this run it was the question "what the lists show" in `precedent/`:
"What do the pages show when there is a great deal to show?" It is no
longer asked (L1506).

The label is `web pages`, chosen by this run: the rule is about what a
page shows, beside L0026 and L0042, which are about how a list is shown.

## State
common · was asked: what the lists show
Accepted as common: the person, 2026-11-26, as card 3 of the steward's first queue (`rulings/2026-11-26-first-queue.md`). In the coordinating session they saw one table with a row per card, not the card as written and not this file: a row that read "A growing list shows its latest 200 with a count; search shows the first 200; the export holds everything", "4 of 4 for the main part", and the view "Yes, but 200 has never met real volume". They said "3. yes".
- pet shop: the person's answer, run 004 (answer 3 of 3)
- school library: the person's answer, run 006 (answer 12), asked again with the pet shop's answer recommended
- school canteen: the person's answer, run 012 (answer 13), asked again with the earlier answer recommended
- maintenance requests: the person's answer, run 013 (answer 13), asked again with the earlier answer recommended

## What would be a regression
A list that only grows shown whole, or cut without saying how many there
are, or cut to rows that are not the latest; a search that shows what does
not match or does not say how many match; a list of what is still open cut
at any number; an export that holds less than was entered.

The case enters 205 of each thing the product's surface names ("lists")
and reads the pages. It does not measure in what order rows stand, nor
which 200 matches a search shows first: those are each product's own.
