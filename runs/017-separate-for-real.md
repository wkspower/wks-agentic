# Run 017 — separate for real

- **Prompt:** none. The instruction was written by the coordinating session and arrived as an automated
  notice that says of itself that it is not the person's. Of the person it reports this: offered two
  next steps, closing the separation gap or ruling on two new cards, their words were "you pick", and
  the coordinating session picked this one. Everything else in it is the coordinating session's.
- **Branch:** `run/017-separate-for-real`, 2026-12-16, started from the base after run 016 was brought
  (47addf2). It changes the base and builds no product.
- **The lessons at the start:** the session had the text "Lessons at the start of this session" from the
  hook before its first action (L0041): fifteen lessons of practice under four labels, five products each
  by a count, two questions asked before, and the next number, L1701.
- **Said plainly:** this session printed `LESSONS.md` whole as its second command, as run 016's did. It
  builds no product, so nothing of its own could take a rule from there; it is one more showing that a
  session reading the tree opens that file.

## Measures
- questions asked: 0
- of them as precedent to confirm: 0
- defects found by looking, every case passing: 0
- minutes, first command to last commit: 37 · as the transcript dates its first and latest answers; the checks and the tries of the five products ran inside them
- tokens in, not from cache: 112
- tokens written to cache: 253443
- tokens read from cache: 14287209
- tokens out: 108878

From `./check --tokens`, run before the last commit: 58 answers of the model in the session's transcript. What the last commit and the last message used is not in them.

## What is true now

**In the tree a new product's session starts in, no other product's own lessons, their cases or its
surface can be read, because they are not there.** Counted on the base at the last commit of this run:

| | before (47addf2) | now |
|---|---|---|
| lesson lines in `LESSONS.md` | 57, of which 42 one product's own | 15, all practice |
| files in `lessons/` | 80 | 40 |
| files in `cases/` | 72 | 37 |
| `surface/` | 5 files | not there |
| `products/` | not there | 5 cards |
| `./check` without a product | 80 lessons, 17 cases run | 40 lessons, 19 cases run |

What the base has of the five products: `products/*.json`, each a name, a branch, the numbers of its own
lessons, the names of the questions asked before that it answered, and the numbers of the lessons of
practice that carry its rules. And `precedent/`, as before.

## Where each product's own went

`./bring --own 47addf2 origin/BRANCH` made, for each product, one commit on top of its branch that adds
`own/` and changes no other file there. `own/` holds the product's own as the base held it at 47addf2:
its surface, the lines of its lessons, their files, their cases. 89 files in all for the five: 47 are
byte for byte what the base held, 37 (the cases) differ only where their first lines name their
lesson's file, `lessons/` now `own/lessons/`, and 5 are the `own/LESSONS.md` files, whose lesson lines
are the lines `LESSONS.md` had. Compared by a script after the commits were made, not by eye.

**Four of the five commits were pushed, and the fifth was thrown away.** Each of the four is a
fast-forward of one commit on its branch; nothing was forced. The tool hire's commit failed its own
branch's check before any push: that branch already holds the shop's own lessons, cases and surface
exactly as the base did, and the case of L0002 there found nine files of twenty lines or more twice.
So `run/016-tool-hire` is as it was (42097e9), its own material is where it always was on it, in the
layout before this run, and `./bring --try` was given a way to read a branch like that.

| Product | Branch | Commit, on top of | `own/` | The branch's own `./check` there | `./bring --try` from this base (a92fa26) |
|---|---|---|---|---|---|
| pet shop | `run/005-labels` | a4cf48e on eba874a, pushed | 9 lessons, 8 cases | passes: 23 lessons, 21 cases run | fails the case of L1502 and no other, as before this run: 45 cases run |
| school library | `run/010-library-rebuild` | e5206d3 on 5174264, pushed | 8 lessons, 7 cases | passes: 39 lessons, 26 cases run | meets it: 48 lessons, 42 cases run |
| school canteen | `run/012-canteen-pos` | 7541e24 on d1d0001, pushed | 8 lessons, 7 cases | passes: 50 lessons, 30 cases run | meets it: 48 lessons, 44 cases run |
| maintenance requests | `run/013-maintenance-requests` | 4cc87e2 on a7f99e2, pushed | 9 lessons, 8 cases | passes: 60 lessons, 31 cases run | meets it: 49 lessons, 43 cases run |
| tool hire | `run/016-tool-hire` | none: 42097e9 as it was | 8 lessons, 7 cases, in the old layout | with the commit that was thrown away it FAILED, L0002: 9 files identical; as it is, run 016 recorded it passing | meets it: 48 lessons, 44 cases run, read from the old layout; the same with the commit that was thrown away |

**Owed for the tool hire's branch.** When the base is next taken into `run/016-tool-hire`, `./bring
--own 47addf2 origin/run/016-tool-hire` comes first. Taking the base in removes the old layout there,
and with it the shop's own lessons, unless `own/` holds them; the two together leave no file twice.
Neither was done: the first alone fails that branch's check, and the second waits for this run to be
on the base. If it is forgotten the check on that branch fails, saying the product declares a label no
lesson carries. That sequence was not tried.

"The branch's own `./check`" is that branch's check, as old as the branch, on its tree with the new
folder, run in a scratch checkout of the commit before it was pushed: it does not read `own/`, so what it shows is that adding the folder broke nothing there. What
reads `own/` is the try: this base's check with the branch's `product/` and `own/`, the general cases
against that surface and the product's own cases from `own/cases/`.

The pet shop's failure is the one runs 015 and 016 recorded: its table of bounds (L0025) has no row
for the day of an appointment. Nothing of the pet shop was changed. It is still the person's.

**What stays on those branches besides.** Each still holds the old tree it was built in, and that tree
holds the other products' rules as they stood when the branch parted: `run/016-tool-hire` has all
four others'. The base is where a new product starts, so the sentence above holds; it does not hold
of a session started on one of those five branches.

## How each thing that had to keep working does

- **Each product keeps what is its own, where its build is:** the table above. Four in `own/`; the
  tool hire in the old layout on its branch, where nothing of it changed.
- **General cases read a product's surface when the product is in the tree:** `caselib.product()` reads
  `own/surface.json`. `./bring --try BRANCH` takes `product/` and `own/` from the branch; where the
  branch has no `own/` it writes one in the scratch copy from the branch's old layout, and says so.
- **Precedent counts products and says how they answered:** the count is from the cards' `answered`;
  how they answered is the sentence in `precedent/`, which was written for all of them. The start text
  reads as it did: "Answered by 5 products (pet shop, school library, school canteen, maintenance
  requests, tool hire)". Where a product is in the tree, its card is held to its lessons' states.
- **Numbers are never changed or reused:** the 42 numbers are on the cards. The check refuses a line
  outside a product's `own/` that takes one, and two cards with one number; `./check --next` counts the
  cards of the run's block. No number was changed.
- **A run's lessons come back correctly:** `./bring` leaves `own/` and `product/` where they are. The
  case of L1102 plants two runs, each with a lesson of practice, a lesson of its own in `own/` and a
  card, brings both in both orders, and requires the practice and the cards on the base and no own
  lesson there.
- **`./check` passes on the base, and the selftest refuses what it refused:** below. The selftest's 37
  wrong trees are all still refused, and 5 more; 8 right trees accepted, and 2 more.

## The proof, and what it cannot see

`cases/1701-*` plants the tree a new product's session starts in (this tree without `product/` and
`own/`), reads every file of it with its own code, and requires: no `own/`, `surface/` or `product/`;
no lesson line with a number a card holds, or with every label a product's name; no lesson file or
case of such a number; no JSON file labelled with a product's name outside `products/`; and cards that
hold their five parts and nothing that could be a sentence. Then eleven bases that still carry
something of a product, each a small change made when the case runs, each refused by that reading and
by `./check`.

It was written first. On the base as it was it failed for want of anything that said which lessons
are a product's own (521e7dc, committed failing). With the cards and nothing else changed it failed
with "LESSONS.md lists L0005, a lesson of the product 'pet shop'". That second failure was seen in a
scratch copy of 47addf2 and is in no commit.

**What it cannot see:**

1. **The history and the other branches.** The cases run without `.git`. Every commit of this branch
   before a92fa26 holds all five products' rules; each product's branch holds its own. Seen in this
   session: the checkout came with this branch alone and 53 commits of it, and `git fetch origin`
   brought the 26 other branches with no question asked. A session that runs `git show
   47addf2:LESSONS.md` reads everything run 016's session read.
2. **A rule retold in prose.** The records of the runs that built products, the history in
   `HANDOFF.md`, `rulings/`, and the files of L1501 to L1505 describe products' rules in sentences.
   `runs/016-tool-hire.md` lists sixteen things its builder decided. Measured before the lessons left:
   12 files outside the products' own lessons and cases shared a run of six words with one of the 42
   sentences. No program tells a rule from a report of one, and a fingerprint of the sentences was
   tried on paper and rejected: the lessons of practice that the steward made from those sentences
   share their words by design.
3. **Whether a card was changed after it left its product.** The base takes cards as they are.

**What would narrow it cheaply**, none of it done here:

- For 1: begin a new product's run with no history, as the handoff already has it for a rebuild (one
  commit of the base's tree on an orphan branch). `./bring` finds where such a branch parted. That
  takes the old commits out of the branch; it does not stop a fetch. Only a repository per product,
  or a session with no credentials for the others, does, and that is the medium to come.
- For 2: move the records of product runs beside their products (`own/runs/`), leaving here a record
  with the measures and what the run showed about the method. That changes what a product's run
  writes, which this run was told not to touch.

## Is "the case is written first" checkable by a machine?

Run 016 said its product's first draft was written before its cases, set aside outside the tree, and
put back after the cases were committed failing. Nothing in the tree could have shown that. Nothing
was built for it here; this is what can be said.

- **From the tree: no.** A tree is one moment. It can show that a case fails on a wrong variant, which
  is whether the case can fail, not when it was written.
- **From the commits: only that a case was once committed failing.** A machine can check out the commit
  that adds a case and see it fail, and a later one and see it pass. Run 016 would pass that: its seven
  cases were committed failing in 62af6fd. The draft was not in any commit.
- **From the session's transcript: the order of what was written, and that is the smallest evidence
  there is.** The transcript, which `./check --tokens` already reads, holds every tool call with its
  time. A machine can give, for each case in force, the time of the first write to its file and the
  time of the first write to anything under `product/`, and whether the case was run and failed
  between the two. Two things escape it: a file written somewhere else and moved in, as in run 016,
  which shows only as a large write outside the tree before the cases; and a design held in the
  session's head. And the transcript is not in the tree: it is gone with the container unless the
  session, or a hook at its end, writes those times into the run's record before the last commit.
- **So:** checkable in part, from the transcript alone, at the end of the session that did the work.
  The smallest evidence would be one more line of the measures, written by a command from the
  transcript: of the cases added in the run, how many had their first write before the first write
  under `product/`. Like the tokens, it would be what the transcript holds, not what happened.

## Lessons added

Two, both `always`, both with a case written before the change.

| Lesson | State | Case first |
|---|---|---|
| L1701 a product's own is in `own/` beside its build and in no other tree | local | yes: committed failing in 521e7dc, the change in a92fa26 |
| L1702 what a tree keeps of a product is its card | local | written and seen failing ("0 products") before `check` knew a card, with its lesson; in the same commit as the change, a92fa26 |

Changed on a case that failed, each saying so in its file or its first lines: L0034 (its sentence: the
surface is `own/surface.json`), and the cases of L0023, L0034, L1102, L1401, L1403 and L1506. The files
of L1401, L1403 and L1506 say what changed under them; their sentences stand. Four cases read `own/`
where a product is and were changed for that with no failure seen first on the base, which has no
product: L0039, L0041, L1402, L1502. The tries of the five products are what ran them.

## The idea, and what is only this medium

| Thing | Idea or medium |
|---|---|
| A product's specification is in one place, with the product, and was never put in front of another product's session | idea |
| The folder `own/`, its four parts, its name | medium |
| It travels on a git branch beside the build; `./bring` skips it by its path | medium |
| What others may know of a product: that it is, how much it holds, which shared questions it answered | idea |
| A JSON card per product under `products/`, with a branch on it | medium |
| A card is worked out from the specification and checked where the specification is, never written by hand | idea |
| `./check --card` | medium |
| A number given to a product's lesson stays given when the lesson is elsewhere | idea |
| Absence is proved by reading the tree a session gets, with wrong trees that must be refused | idea |
| The reading is of files in a copy without `.git` | medium, and the reason history is not seen |
| `./bring --own`, which gave four old branches their folder once | medium, and used once |
| `./bring --try` reading a branch that keeps its own in the old layout | medium, for one branch |
| The old trees still on the product branches | medium, a leftover of how those branches were made |

## The check at the end

`./check` passes on the base:

> lessons 40 · in force 25 · not in force 15 · with a case 34 · prose only 6 · cases run 19 · cases not run 18 · product: none · product 0 lines · cases in force 2247 lines · at the start of a session CLAUDE.md 11483 bytes and 3988 characters from the hook (3988 with no product) · 27 s

`./check --selftest`: accepted 10 of 10 right trees, refused 42 of 42 wrong trees.

## Decided by the builder, not asked

1. The folder is `own/`, at the root, beside `product/` and not inside it: `product/` may be deleted and
   rebuilt, and `own/` is what the rebuild is made from.
2. The surface goes in `own/` with the lessons, as one file, `own/surface.json`.
3. What leaves the base is what the instruction's sentence names: lessons, cases, surface. Run records,
   the handoff's history and `rulings/` stay, and are named as what the case cannot see.
4. A card has five parts and the branch is one of them. The check does not look the branch up.
5. A card is written by `./check --card` and held to `own/` by the check; in a tree with no product
   it is trusted.
6. The product branches were not rebuilt on the new base. Four got one commit that adds a folder; each
   still carries its old tree.
7. Those four commits were pushed to branches that are not this run's. The instruction allowed it ("This
   run may write to those branches if that is the smallest honest way"); the instruction is the
   coordinating session's and not the person's, and the choice to use it was this session's. Without
   them the current form of those four products' lessons and surfaces would be in the base's history
   and nowhere else.
8. The tool hire's branch was left alone when its commit failed its check, and `./bring --try` was
   taught to read the old layout. That change to `bring` has no case: the try of the tool hire shop
   is the only thing that ran it.
9. `./bring --own` is a command of `bring` and stays in it, though it was needed once: L1102 says
   nothing crosses branches by hand.
10. The 37 moved cases had `lessons/` changed to `own/lessons/` where they name their lesson's file.
11. The order of the products that answered a question is that of their lowest lesson number, with the
    product in the tree or without it. The case of L1702 failed on the difference.
12. The check refuses any JSON file outside `products/` labelled with a product's name, wherever it is.
    The case of L1701 failed on a surface put under `runs/`.
13. No fingerprint of the removed sentences is kept. It would have flagged the lessons of practice
    made from them.
14. The case of L1403 lost its last measurement, that no case of a lesson answering a question runs
    for a product of practice alone, because those lessons are not in the tree. It now compares the
    cases in force with the questions and without them.
15. L1701 and L1702 are `always`, like L1401 to L1404: they are how the work is kept, not a product's.
16. The sentence of L0034 was changed to name `own/surface.json`; four lesson files that said "in
    `surface/`" were corrected in that phrase.
17. `HANDOFF.md` got a new top and its section on starting a product; its history was left as written.

## Time and sub-agents

No sub-agent was used. The minutes are in the measures.

## What was not verified

- The person has seen none of this: not L1701, L1702, the cards, or the commits on the product branches.
- No new product was started from this base. That a session there cannot read another product's
  lessons is shown by a case that reads the tree, not by a session that tried.
- What a sixth product pays for having no other surface to look at.
- `./bring --try` reading the old layout has no case; and taking the base into `run/016-tool-hire`
  after `./bring --own` was not tried.
- A real run coming back through `./bring` with an `own/` and a card: the case plants it in scratch
  repositories; no real run has done it.
- A rebuild of a product from `own/` alone.
- The cases of L0039, L0041, L1402 and L1502 with a product were run by the five tries and not
  otherwise.
