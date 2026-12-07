# L1609 — Where a cell of a list holds two things, they are read apart at every width

## Reason
A cell often holds a thing and a note about it: a tool and its unit number,
a customer and their company, the day out and the day due. In the table
each sits on its own line. On a narrow screen the same row is a card, and
if its parts are set one after another with nothing between them they are
read as one word: "Hammer drill SDSunit 0101" is not a tool anyone has,
and "out 2026-12-01due 2026-12-03" has to be taken apart by eye at the
counter. The words are all there, so no check of what a page contains
sees it; only what the browser shows does.

So the parts of a cell are apart in what is shown, on a card as in a
table: each on its own line, or with a space between. And they are apart
in the page as written too, so that the cell reads right where the style
does not reach.

## Source
A defect found in run 016, 2026-12-07, by the agent reading its own
screenshots of the tool hire shop at 390 px, with all 41 cases in force
passing (L0013). The first build set every part of a cell in one line on a
card, with no space written between them. The same reading at 1100 px
found "#3returned" on the list of ended hires: a hire's number and its
state, touching. The case was written and seen to fail before the fix.

The label is `web pages` because nothing in it is the tool hire shop's:
any list with two things in a cell can do this. What the case says of the
other four products' builds is in `runs/016-tool-hire.md`. The person has
not seen this lesson.

## State
local
- tool hire: a defect read in a screenshot at 390 px with all 41 cases passing, run 016

## What would be a regression
A card, or a table, that shows the end of one thing in a cell run into the
start of the next.

The case reads every cell of the lists the product's surface names
("cards") at 390 px and 1100 px, and compares what the browser shows with
the parts the cell is made of. It does not read a button, which has its
own box, and it does not judge whether a space is enough to tell two
things apart.
