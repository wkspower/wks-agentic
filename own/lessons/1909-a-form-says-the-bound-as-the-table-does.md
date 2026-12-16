# L1909 — Where a form says the bound of what is typed into it, it says it in the words of the table of bounds

## Reason
The table of bounds (L1902) is what the server holds an input to. The
label over the input is what the person at the desk reads. Written apart,
the two drift: the booking form said the phone was "5 to 20 digits, with
spaces and + - ( ) allowed", and the bound is 5 to 20 characters, so that
"+55 (11) 5550-0177", twelve digits, is right by the table and looks wrong
by the label, and "5550" with a space after it reads as allowed. Nothing
refused anything it should not: the form only told the person something
else than the rule.

So every input a person types into carries, in its label, the bound of its
row of the table, word for word. A bound is then changed in two places that
a program can compare, and never in one.

## Source
A defect found in run 019, 2026-12-16, by the agent reading its own
screenshot of the booking form at 390 px, with every case in force passing
when run by hand (L0013). The case was written and seen to fail before the
labels were changed. It failed on the first label it read, the day shown
on the first page, which gave no bound at all; the labels of the capacity,
the rate, the day of a booking, the phone, the purpose and the weeks each
gave their numbers in other words than their row, or left part of it out,
and were changed with it.

The label is the hall's own because the case was born here (L0024) and no
other product was tried against it. Nothing in it is about halls: it would
hold for any product with a table of bounds. The person has not seen this
lesson.

## State
local
- hall booking: a defect read in a screenshot at 390 px with every case passing, run 019

## What would be a regression
A label that gives another bound than its row of the table, or part of it.

The case reads the table from the file of L1902 and, on every page that has
a form, the label around each input a person types into; which row an input
goes by is the surface's ("bounds", "typed"). It does not judge whether the
words of the table are clear to a person.
