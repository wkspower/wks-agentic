# L1506 — A question the steward has ruled on says so where it is kept: ruled yes, it leaves `precedent/` and is given as its lesson of practice, named by the products' own lessons it carries; ruled no, its file says so, on how many products and where the person's words are, and it is still asked

## Reason
Run 014 made seven questions precedent and seven cards for the steward,
and built nothing for what a ruling does. The first rulings showed the two
gaps. A question ruled yes would have gone on being put to every new
product, beside the lesson that now answers it. A question ruled no looked
exactly like one never ruled on, so the next queue would have proposed it
again on the same four answers.

So a ruling leaves a mark a machine reads, in the place the thing is kept:

- **Ruled yes.** The file leaves `precedent/`. The lesson of practice that
  carries the rule says on the first line of its state which question it
  was (`candidate · was asked: NAME`), and each product's own lesson that
  answered the question says which lesson now carries the rule
  (`local · carried by: L1501`). Such a lesson is local again: what it
  still holds is that business's alone. A new product's session is given
  the lesson under its label and is not asked.
- **Ruled no.** The file stays and gains `## Ruled`: first line
  `no · on N products`, then the file in `rulings/` that holds the
  person's words. It is asked of every new product as before. `./check`
  prints the ruling beside the count, and when another product has
  answered since, says so: that is new evidence, and the only ground for
  a card on it.

Nothing here says what the person said. The words are in `rulings/`,
written by the session that heard them (L0037); this is the pointer.

`./check` refuses: a file in `precedent/` ruled yes; a ruling with no
record named or with one that is not there; a no on more products than
answered; a lesson that says it was a question still in `precedent/`; and
`carried by:` anywhere but in a product's own lesson, naming a lesson of
practice.

## Source
The coordinating session's instruction for run 015, 2026-11-26, which came
as an automated notice and says of itself that it is not the person's:
"A question the person has ruled yes on is no longer asked, so it should
leave the precedent a new product's session is given, and its lesson
should arrive as practice instead", and of card 5, "Record in the way this
tree records things that it was ruled on and how, so that it is not
proposed again on the same evidence; point to the rulings file for the
person's words." The rulings are in `rulings/2026-11-26-first-queue.md`.
This run's: the two clauses on a state's first line, `## Ruled` and its
first line, that a product's own lesson goes back to local, and that a
later answer reopens a no.

Run 016, 2026-12-07, on a failing case: the case planted a fifth product
and required the words "1 more answered since". The tool hire shop is a
real fifth product and answered "who uses it" (its L1601), so the planted
one became the second since the no and the case failed on a right tree. It
now reads how many the tree already says and requires one more. The
lesson's sentence is unchanged; the person has not seen the change.

Changed by run 017, 2026-12-16, on a case that failed: "named by the
products' own lessons it carries" is read, in a tree with no product, from
the products' cards, each of which lists the lessons of practice that
carry its rules and is held to its product's lessons where they are
(L1702). The case failed with "no product's own lesson says it is carried
by it".

Run 018, 2026-12-16, on a failing case: the steward's second queue ruled
"who uses it" a second time, on five products, and the file now names two
records in `rulings/`. The check looked for the first record named and no
further; the case planted a file whose later record is not there, and the
check accepted it. Every record named must now be there. The first line
stays `no · on N products`, N the products it was last ruled on; the lines
under it say each ruling and its record. The sentence is unchanged; the
person has not seen the change.

## State
local
- the scaffold: the coordinating session's instruction, run 015, on the rulings of 2026-11-26

## What would be a regression
A question ruled yes still put to a new product; a question ruled no
proposed again with no new answer; a ruling in the tree that does not lead
to the person's words; a session writing those words itself.
