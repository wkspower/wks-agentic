# L1702 — What a tree keeps of each product is its card under `products/`: its name, its branch, the numbers of its own lessons, the questions asked before that it answered and the lessons of practice that carry its rules; `./check --card` writes it from `own/`, the check holds it to that wherever `own/` is, and a number on a card is never given again

## Reason
With a product's own lessons out of the base (L1701), four things the base
worked out from them had nothing left to be worked out from:

- that the product exists and how many lessons it holds, which a new
  product's session is told (L1401);
- which questions asked before it answered, which precedent counts
  (L1403), and how many answered since a ruling of no (L1506);
- which lessons of practice carry what its own lessons once said (L1506);
- which lesson numbers are given. L0005 is the pet shop's for good (L1101)
  and is in no line of the base any more.

A card holds exactly those: `label`, `branch`, `lessons`, `answered`,
`carried`, in that order and nothing else. A lesson on it is its number.
A question is its name in `precedent/`; how the products answered is the
sentence there, which was always written for all of them together. No
part of a card can hold a rule, and the case of L1701 refuses one that
tries.

Nobody writes a card. `./check --card` works it out from `own/`: the
lines of `own/LESSONS.md`, and the first line of each lesson's state
(`asked before:`, `carried by:`). Wherever `own/` is, in a run's tree or
in the scratch copy of `./bring --try`, the check compares the card with
what `own/` gives and fails on any difference but the branch. In a tree
with no product the cards are taken as they are: they were checked where
the product was, and they come to the base through `./bring` as any file
one side added. The lesson L1403 had, "a count that is written down and
not worked out", is kept in that sense: counted from the cards, and each
card held to its product's lessons where those are.

A number on a card is given. The check refuses it on any line outside
that product's `own/`, and on two cards; the next number of a run counts
the cards of its block too.

The branch is where the product is built today. It is also the list of
products and their branches that the handoff kept in prose, now where a
machine reads it. The check does not look the branch up.

The idea: what others may know of a product is that it is, how much it
holds, and which shared questions it answered, and none of what it
decided. A JSON file per product, written by a command, is this medium.

## Source
The coordinating session's instruction for run 017, 2026-12-16, an
automated notice that says it is not the person's: "Precedent still counts
products that answered a question, and still says how they answered,
without a session being able to open their rules. Today the count is taken
from the products' own lessons, which will no longer be in the base", and
"Lesson numbers already given never change or get reused, including those
of lessons that leave the base." That it is a card per product, what the
five parts are, that a command writes it and the check holds it to `own/`,
and that the branch is on it, are this run's. Seen while building it: with
the lessons gone and no card, the cases of L1401, L1403 and L1506 failed
with "0 products". The person has not seen this lesson.

## State
local
- the scaffold: with the own lessons out of the base nothing counted the products, the coordinating session's instruction, run 017

## What would be a regression
A card written by hand that its product's lessons do not bear out; a
count of products that differs with and without the product in the tree;
a number of a lesson that left the base given to another; a card that
holds a sentence.
