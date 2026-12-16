# L1403 — A question that earlier products answered is put to the person as precedent, saying how many products answered it and how, with the same answer offered; precedent is evidence shown to the person and is never in force

## Reason
Runs 006, 012 and 013 each asked four questions that earlier products had
already answered, and each offered the earlier answer as its
recommendation. They could, because every product's lessons were in front
of them. L1401 takes those lessons away from a new product's session, and
with them what made the recommendations.

So what is kept is the question, not the rules. A file under `precedent/`
has a name, the question as it was asked, and how the products answered
it, in a sentence each. Which products is not written there: a product's
own lesson says in its state that it answers that question (L1402), and the
count is worked out from those. With no product, `./check --start` prints
each: its question, how many products answered and which, and the answer.

The session then asks "four products answered this way; the same here?",
and counts that question apart in its record (L1404). A yes becomes a
lesson of the new product, its own, a candidate that names the question.
A no is that product's decision and takes nothing from the others.

Precedent is never in force: no case runs because of it, and a product
that answers otherwise breaks nothing. Four products answering alike is
evidence for the person and for the steward; what it is evidence of is that
four businesses were offered one recommendation and took it.

A question is precedent when products of two or more answered it. `./check`
refuses a file in `precedent/` that fewer name, one with no question or no
answer, and a lesson that names a question with no file.

The idea is that precedent travels as evidence when the rules do not. The
folder and the sentence in the start text are this medium.

## Source
The coordinating session's instruction for run 014, 2026-11-26, which arrived as an automated notice and says itself that it is not the person's. The person's own words, as that notice reports them: of a set of proposals made by four agents that had not read this repository, "it seems to be the right track"; and "totally agreed" to the coordinating session's plan to do a first step called "separate and measure" here, as a transitional home, the medium left for later. That instruction: "Hiding other products' rules also removes what gave new
products their recommendations for those repeated questions [...]
Precedent is evidence shown to the person, not a rule in force." The four
questions it names are in the records of runs 006, 012 and 013. Three more
were read out of the lessons by this run and are its own finding, said so
in the run record. That the products are counted from the lessons, and that
precedent is printed only while there is no product, are this run's. The
person has not seen this lesson.

Changed by run 017, 2026-12-16, on a case that failed: the products that
answered a question are counted from their cards under `products/`, each
of which names the questions its product answered and is held to that
product's lessons where they are (L1702). The lessons themselves are no
longer in a tree with no product (L1701). The case failed with "answered
by 0 products". Its last part looked for cases of lessons that answer a
question; with those lessons gone it compares the cases in force with the
questions and with none.

## State
local
- the scaffold: the coordinating session's instruction, run 014

## What would be a regression
A new product's session is not told that a question was answered before,
or by how many; a precedent that puts a case in force; a count that is
written down and not worked out.
