# L0032 — The catalogue and the borrowers are searched and show the first 200 matches, saying how many there are; loans out and overdue are shown in full, loans that ended (returned or lost) the latest 200; `/export.json` holds everything

## Reason
A school library has thousands of titles and hundreds of borrowers; nobody
reads such a list, they search it. The search box looks in title, author,
ISBN and shelf mark, or in name and class, without regard to capitals. A
page shows at most 200 rows and always says how many matched, so that a cut
list is never taken for the whole (the reasoning of L0021). Loans out and
overdue loans are the work still to do and are never cut; the loans page is
searched by copy number, title or borrower. Loans that have ended are on one
page, the latest 200 by the day they ended: returned, or lost while out and
shown as lost (L0031). The whole record is in `/export.json`.

## Source
The person, run 006, 2026-11-20: "Ok" to the fourteen recommendations asked in
one round before building (answer 12). Run 007, 2026-11-20: the page of
returned loans also holds the loans that ended as lost, which follows from
the change to L0031 and has the same source.
Accepted by the person on 2026-11-20 with one "ok", from a one-line summary of this lesson given in another session; the person has not read this file.

## State
local · carried by: L1503
Until run 015 a candidate, as this product's answer to the question "what the lists show" (card 3, now L1503), asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-11-26-first-queue.md`. The rule the products share is carried as practice by L1503, whose case is general. This lesson stays in force for this product and keeps what is its alone: which of the library's lists are searched and by what, that loans out and overdue are the ones shown in full, and that loans that ended are the list that grows.
- school library: the person's answer, run 006 (answer 12), asked again with the pet shop's answer recommended

## What would be a regression
More than 200 titles, borrowers or returned loans on one page, a page silent
about rows it does not show, a search that returns rows that do not match,
an open loan missing from the loans page, or a row missing from
`/export.json`.
