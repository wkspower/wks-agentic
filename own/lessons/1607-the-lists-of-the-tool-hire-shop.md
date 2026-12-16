# L1607 — The lists of the tool hire shop, their order and what is searched

## Reason
That a list shows its latest 200 and says how many there are, that a
search shows its first 200 matches and that what is open is shown in full
is practice (L1503). Which lists there are is this shop's own:

- **Out**: every hire that is out, in full, the soonest due first, because
  the next thing to happen at the desk is the next tool due.
- **Overdue**: every hire out past its due day, in full, the most overdue
  first, each saying how many days late.
- **Ended**: hires returned, returned damaged, lost or voided, the latest
  ended first, 200 of them.
- **Tools**: searched by name or by unit number, in order of name. The
  number is searched because a tool on the counter shows its tag, not its
  name in the catalogue.
- **Customers**: searched by name, company, phone or ID, in order of name.
- A tool's page lists all its units; a customer's page what they have out,
  in full, and their ended hires, the latest 200.

A search does not regard capitals, and `%` and `_` in it are those
characters and nothing else.

## Source
The person's answer 11 in run 016, 2026-12-07. The question was put with a recommendation and answered, with the ten others of the round, by one typed word: "Accepted". They saw the recommendation, a few lines, and not this file (L0037).

Decided by the builder and not asked: the order of each list, that a
voided hire is listed with the ended ones, and what each search looks at.

## State
local
- tool hire: the person's answer, run 016 (answer 11)

## What would be a regression
A list in another order; a hire that is out missing from Out, or one
that is not overdue on Overdue; a tool not found by its unit number, or a
customer not found by phone.
