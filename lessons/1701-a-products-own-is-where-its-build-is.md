# L1701 — A product's own lessons, their cases and its surface are in `own/` beside its build and in no other tree: a tree with no product holds none of them, and `./bring` takes none

## Reason
Run 014 called a product's own lessons its specification and stopped
printing them at the start of another product's session (L1401). They
stayed in the base: lines of `LESSONS.md`, files under `lessons/`, cases,
a surface each. Run 016, the fifth product, printed `LESSONS.md` whole
while reading the tree, saw the rules of the four other businesses, said
so, and wrote that one of its own choices may trace to a line it saw.
Between a session and those rules stood one sentence of the handoff, "do
not read them". That is a thing left to the session, which L0041 says
nothing at the start may be.

So they are not there. What is a product's own is in one folder, `own/`,
in the tree its product is built in:

| Path | Holds |
|---|---|
| `own/LESSONS.md` | The lines of its own lessons: every label the product's name. |
| `own/lessons/` | Their files, with reason, source and state. |
| `own/cases/` | Their cases. Run from the root, as every case is. |
| `own/surface.json` | Its surface: what a case under a general label may know about it (L0034). |

The base has no `own/` and no `surface/`. `./bring` leaves `own/` where it
is, as it leaves `product/`, so a run's lessons of practice reach the base
and its product's own do not, with no rule to apply to each line: they are
in another folder. `./bring --try BRANCH` takes `product/` and `own/` from
the branch into a scratch copy of this tree, and the check there runs the
general cases against that surface and the product's own cases as well.

The check refuses, in any tree: `own/` with no product that declares its
name; `surface/`; a lesson outside `own/LESSONS.md` whose every label is a
product's name, or whose number a product's card holds (L1702); a line in
`own/LESSONS.md` under any other label; a case that is not where its
lesson is.

**The five products.** On 2026-12-16 `./bring --own 47addf2 BRANCH` gave
the branches of four products one commit each that adds `own/` as the base
held that product's own at 47addf2, the last commit before this run, and
changes nothing else there. Where a case names the file of its lesson,
`lessons/` became `own/lessons/`; no other byte differs. They needed it:
runs 014 to 016 had changed those lessons and surfaces on the base and
never on the branches. The fifth, the tool hire shop on
`run/016-tool-hire`, got no commit. Its branch already holds its own
exactly as the base did, in the layout of its time, and a second copy
beside it failed that branch's check on the case of L0002: nine files
twice. `./bring --try` reads such a branch where it keeps its own. The run
record says which commit is on which branch and what each said to `./check`
and to `./bring --try`. All five branches keep the old tree they were
built in, which holds the other products' rules as they stood when the
branch parted. No new product starts there.

**What the case cannot see**, and so what this lesson does not promise:

- *The history and the other branches.* The cases run in a copy of the
  tree with no `.git`. Every commit of the base before this run holds all
  five products' rules, and each product's branch holds its own. A session
  that runs `git show 47addf2:LESSONS.md` or `git fetch origin
  run/016-tool-hire` reads them. Seen in this run: the session's checkout
  came with its own branch alone and 53 commits of it, and one `git fetch`
  brought every other branch without a question.
- *A rule retold in prose.* The records of the runs that built a product
  (`runs/016-tool-hire.md` lists sixteen things its builder decided), the
  history in `HANDOFF.md`, the steward's cards in `rulings/`, and the files
  of L1501 to L1505, which say what each product kept, speak of the
  products' rules in sentences. No program tells a rule from a report of
  one. Measured before the lessons left: 12 files outside the products'
  own lessons and cases shared a run of six words with one of the 42
  sentences: the handoff, five run records, the steward's ruling, three
  lessons of practice made from those sentences and one of their cases,
  and one surface.
- *What a card could be made to say.* A card's five parts are names and
  numbers and the case refuses any other; a name of a question in
  `precedent/` is still a name somebody chose.

What would narrow it, cheaply: a new product's run begun with no history,
as the handoff has it for a rebuild (`git checkout --orphan`, one commit
of the base's tree), so that its branch holds no earlier commit; and the
records of product runs moved beside their products, leaving in the base
their measures. Neither was done here. Neither stops a fetch: only a
repository per product does, and that is the medium.

The idea: a specification is in one place, with the thing it specifies,
and another product's session cannot open it because it was never put in
front of it. The folder's name, that it travels on a git branch, and
`./bring --own`, which was needed once, are this medium.

## Source
The coordinating session's instruction for run 017, 2026-12-16, which
arrived as an automated notice and says of itself that it is not the
person's. Of the person it reports only this: offered two next steps,
closing the separation gap or ruling on two new cards, their words were
"you pick", and the coordinating session picked this one. The evidence is
run 016's own record and handoff: "It printed `LESSONS.md` whole before it
asked, and so saw the other products' own lessons." The sentence to make
true is the instruction's: "In the tree a new product's session starts in,
no other product's own lessons, their cases, or its surface can be read,
because they are not there." How was left to this run: the folder, its
name, that the surface goes with it, that the branches were given a commit
and not rebuilt, and where the line of what leaves the base was drawn
(lessons, cases and surface, as the sentence says, and not the run
records) are this run's. The person has not seen this lesson.

Six cases failed when the lessons left, each because it had read the
products' rules out of the base: those of L0034, L1102, L1401, L1403 and
L1506, and that of L0023 for want of this lesson's line. Each was changed
on that failure and says so in its first lines.

## State
local
- the scaffold: run 016's session read the other products' rules in the base; the coordinating session's instruction, run 017

## What would be a regression
A line, a lesson file, a case or a surface of a product in a tree where
that product is not built; `./bring` taking any of them to the base; a
product tried against the base without its own cases; a sentence that
tells a session not to read something that is in its tree.
