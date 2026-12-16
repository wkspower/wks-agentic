# Run 018 — second rulings

- **Prompt:** none under `prompts/`. This run changes the base and builds no product.
- **Branch:** `run/018-second-rulings`, 2026-12-16, started from `77d29f7`, the base with run 017
  brought and the rulings file of the second queue.
- **The lessons at the start:** the session had the text "Lessons at the start of this session" from
  the hook before its first action (L0041): run 018, L1801 next, no product, four labels of practice
  with fifteen lessons, five products by a count, two questions asked before.
- This record was begun with the run's first lesson, as L1101 asks, and written in full at the end.

## Measures
- questions asked: 0
- of them as precedent to confirm: 0
- defects found by looking, every case passing: 0 · one defect in `./bring` was found by a check that failed, and is told below; it was not found by looking
- minutes, first command to last commit: 36 · as the transcript dates its first and latest answers, 14:48 to 15:24 UTC; the tries and the branches' checks ran inside them
- tokens in, not from cache: 85
- tokens written to cache: 234997
- tokens read from cache: 10473825
- tokens out: 63459

## Whose words are whose

The instruction came as an automated notice that says of itself: "This message is written by the
coordinating session, not by the person." The person's rulings are in
`rulings/2026-12-16-second-queue.md`, written by the session that heard them. This run read that file
and heard nothing. **No line written in this run says the person accepted, read or decided anything**:
where the tree records that a ruling was made, it names that file and stops (L0037, L1506).

**Owed by the coordinating session:** the line `Accepted as common:` in the state of L1801, saying what
the person saw and how they said it. The file says so under `## State`. Until then it is a candidate.

## What was done

| Card | Ruled (see the rulings file) | Lesson | Label | Case | The question in `precedent/` |
|---|---|---|---|---|---|
| A who uses it | keep asking | none | | | stays; `## Ruled` now says `no · on 5 products` and names both records |
| B the server sets the date | accept | L1801 | `web pages` | `cases/1801-*` | removed |

### Card B: L1801

The sentence is the one the rulings file gives under "As ruled": "The day something is recorded comes
from the server's clock; no form asks for it." The lesson's file says what it leaves alone: a day a
person chooses for something still to happen (the day of an appointment, a due date, a number of days
asked for), when a thing falls due, what is overdue, and whether a day is kept at all.

**The label is `web pages`.** The second half of the sentence is about forms, and in all five products
a thing is recorded by a form on a page; L1501 to L1504, about those same forms and what is kept of
them, are under it. All five products declare it, so the case runs for each. A label of its own was
not made, for the reason run 015 gave: no product declares one, and `product/LABELS` is the product's.
`web pages` now brings eleven lessons.

**The case, made general from the four products' own (L0024).** The cases of L0029, L1206, L1305 and
L1604 each start their product on a day with `--today`, record something with a wrong day in the form,
and read the day kept; around that each measures its own business (14 days and two renewals, the cash
of a day, 1, 7 and 30 days, the days asked for). The general case keeps the shared part and reads the
rest from a new part of the surface, `recorded`:

| In the surface | What it says |
|---|---|
| `records` | each thing recorded: what it is, the page its form is on, the address it posts to, what the form sends, and the row and field where its day is kept |
| `posts` | what must exist before |
| `clock`, `says` | how the product is started on another day, and where `/export.json` says its day; left out where it cannot be |
| `chosen` | each input that takes a day a person chooses, by form and name, with what day it is |
| `pages` | the pages a person types on, once those things are recorded |

It measures: each record's form is on its page; the form has no input named as the field of the day
and no input for a day that the surface does not name as chosen; posted with another day (2000-01-01)
under every name a day might be sent by, the day kept is the server's; on the other pages every input
that takes a day is one the surface names, and every one it names is there. Four wrong variants, each
a fault at the interface: the day recorded is the one the form sent; what is recorded carries the day
before the server's; the form that records a thing asks for its day; a page asks for a day the surface
does not name.

Case first: written and run before any surface had the part, it failed on all five products with "the
surface of this product has no part 'recorded' …: nothing was measured". That was seen in scratch
copies and is in no commit: on the base the case is not in force, and the part is on five other
branches. A first form of it read the pages before the records were made and failed on three products
with a 404; the pages are now read after, and the surface names them.

What it measured on each build, run by `./bring --try`, checks passed and wrong variants refused:

| | pet shop | school library | school canteen | maintenance requests | tool hire |
|---|---|---|---|---|---|
| Records tried | a sale | a loan, a return | a top-up, a sale, the void of a sale | a request, a request done (each with its history row) | a hire, a return, a second hire, its void |
| Day | the machine's own | 2031-03-04 | 2031-03-04 | 2031-03-04 | 2031-03-04 |
| Chosen days named | the day of an appointment | none | the day whose totals are shown | none | none |
| Case 1801 | 18, 4 of 4 | 20, 4 of 4 | 27, 4 of 4 | 23, 4 of 4 | 31, 4 of 4 |

### The pet shop: it meets L1801

It never answered the question. Found by driving its build over HTTP, with no source read:

- **A sale is its one record that carries a day.** `sales.at` holds a day and a minute
  ("2026-12-16 14:50"). Posted with 2000-01-01 under `at`, `day`, `date`, `today`, `when`, `created`
  and `recorded`, the sale is recorded at the server's day. The form on `/sales/new` has no input for it.
- **The day of an appointment is typed, and is the one input for a day on its pages.** It is the day
  the appointment will be, not a day anything was recorded: the sentence as ruled leaves it alone, and
  the surface names it under `chosen`. The case does not measure it.
- **When an appointment was booked is not recorded at all**, and neither is when a sale was voided or
  an appointment cancelled: `voided` and `cancelled` are yes or no. So "whether the day an appointment
  was recorded comes from the server" has no answer: there is no such day. L1801 does not ask that one
  be kept. Whether the pet shop should keep them is a question about the pet shop, not a failure of
  this lesson.
- **It cannot be started on another day.** It has no `--today`. The other four are measured on a day
  that is not the machine's, which shows the day kept follows the product's clock; the pet shop is
  measured on the machine's own day, which shows only that the day kept is today's and not the form's.
- **Nothing of the pet shop was changed but its surface**, which gained the part. Its try fails on
  L1502's case and on no other, exactly as since run 015: the day of an appointment has no row in the
  table of bounds of L0025. That is still the person's.

### The four lessons of products

L0029 of the library, L1206 of the canteen, L1305 of the tracker, L1604 of the tool hire shop. Each
stays, with its line, its reason, its source and its case untouched, in force for its product. In
each, the state went from `candidate · asked before: the server sets every date` to
`local · carried by: L1801`, with one paragraph: which question it answered, that the ruling is in the
rulings file, which lesson of practice now carries what the products share, and what this lesson keeps
that is its business's alone. They are where those lessons live, in `own/` on each product's branch.

**Could the branches have been left alone? No, as this tree is built.** The check holds a product's
card to its `own/` wherever `own/` is (L1702), and a card that says its product answered a question
no longer in `precedent/` is refused. So with the question gone, the four cards had to change, and a
card comes from `own/` by `./check --card`. Left alone, either the base would fail its own check or
every try of those four would. One commit on each branch was the smallest honest way.

### Card A: who uses it

`precedent/who-uses-it.md` says under `## Ruled`: `no · on 5 products`, then each ruling with its
record. `./check` and `./check --states` print:

    precedent 'who uses it': 5 products (pet shop, school library, school canteen, maintenance requests, tool hire) · ruled no on 5: not to be proposed again until another product answers it

Before this run that line ended "ruled no on 4: 1 more answered since", which is the ground the card
was made on. A sixth answer puts it back. It is asked of a new product as before, and is now the only
question in the start text.

The check looked for the first record a ruling names and no further. The case of L1506 was given a
file ruled twice whose later record is not there; the check accepted it; every record named must now
be there. Seen failing ("wrong tree ACCEPTED … the record of the later ruling is not there"), then
fixed; in one commit with the rest.

## What was pushed, and where

| Branch | Commit, on top of | What it changes | That branch's own `./check` on it | `./bring --try` from this base (49deee1) |
|---|---|---|---|---|
| pet shop, `run/005-labels` | abf6f5c on a4cf48e | `own/surface.json`: the part `recorded` | passes: 23 lessons, 21 cases run | fails the case of L1502 and no other, as before: 50 lessons, 46 cases run |
| school library, `run/010-library-rebuild` | 39a05a1 on e5206d3 | the part; the state of L0029 | passes: 39 lessons, 26 cases run | meets it: 49 lessons, 43 cases run |
| school canteen, `run/012-canteen-pos` | 6e557c6 on 7541e24 | the part; the state of L1206 | passes: 50 lessons, 30 cases run | meets it: 49 lessons, 45 cases run |
| maintenance requests, `run/013-maintenance-requests` | 112f705 on 4cc87e2 | the part; the state of L1305 | passes: 60 lessons, 31 cases run | meets it: 50 lessons, 44 cases run |
| tool hire, `run/016-tool-hire` | 39ca3b8, 04b80ce, 0bd6e89 on 42097e9 | see below | passes, in the new layout: 49 lessons, 45 cases run | meets it: 49 lessons, 45 cases run |

Each is a fast-forward; nothing was forced. No file under `product/` was changed on any branch. Each
try ran one case more than run 017's did.

"That branch's own `./check`" on the first four is a check as old as the branch, which does not read
`own/`: it shows that the commit broke nothing there, and nothing about the new part. What reads the
part is the try. On the tool hire's branch the check is this base's and reads everything.

### The tool hire's branch, and what run 017 left owed

Carrying out card B needed it. That branch kept the shop's own lessons in the layout before run 017,
under a check that would have refused `carried by: L1801`, a lesson not in that tree. So:

1. `./bring --own 47addf2 origin/run/016-tool-hire`: one commit, 39ca3b8, that adds `own/`, 17 files.
   Alone it fails that branch's check, as run 017 found (L0002: nine files twice).
2. On the branch, `./bring run/018-second-rulings`, run by the branch's own `bring`, the one of run
   016: 125 files changed, lessons brought L0034, L1701, L1702, L1801, parted at 42097e9. The old
   layout went, the other four products' lessons, cases and surfaces with it; `own/` stayed.
3. Its check then failed on four things. Three were this run's to do there: the state of L1604, the
   part `recorded`, and the card. **The fourth was a defect in `./bring`:** every file of `surface/`
   had been removed and the folder was left, empty, and the check said "surface/ is in this tree". git
   keeps no empty folder, so the commit never held it; the tree `./bring` leaves, which its own check
   reads, did.
4. With those put right the check passed: 49 lessons, 45 cases run. Committed as 04b80ce.
5. The defect was given a case before its fix: the case of L1102 plants a folder the other side
   emptied, and failed; `./bring` now removes an emptied folder with its files. No new lesson: L1102
   says what one side changed is taken, and this was that, not done. Its file says what happened. The
   fix was brought into the branch too (0bd6e89), and its check passed again.

So the sequence run 017 left untried works, with one thing to do by hand that is now done by the tool.
Not shown: the same on the other four branches, which still hold their old trees beside `own/`.

## What it cost that a product's own is not in the base

This is the first general case written since run 017. Run 015 wrote five in one tree: the products'
cases were there to read, the surfaces were there to add to, and one commit held everything.

| Step | Run 015, all in the base | This run |
|---|---|---|
| Read the products' own cases to generalise from | open the files | fetch five branches, `git show` four cases, four lesson files and five surfaces |
| Give each surface its part | edit five files in the tree | five branches, five commits, five pushes |
| See the case fail, then pass | run it from the root with `SHOP=` and `SURFACE=` | build a scratch tree per product (this tree, that branch's `product/` and `own/`) and run it there; `./bring --try` reads only what is committed on both sides, so it could not be used while writing |
| The base's own check | ran nothing of the products then either | the same; and the new case is not in force here, so `./check` passing on the base says nothing about it |
| The products' lessons say what carries them | eighteen edits in the tree | four edits on four branches |
| The cards | did not exist | written by `./check --card` in the scratch trees and carried to the base as files, since no card can be written where no product is |
| One branch in an old layout | did not exist | two more steps and a defect found |

Not measured apart, so no number is given: once the case and the five parts worked in scratch copies,
what remained was getting them where the tries could read them and the tool hire's branch into a
layout that could hold them, and most of that was waiting on whole checks of about two minutes each:
five tries, four branches' own checks, and three on the tool hire's branch. No sub-agent was used.

It also means **this session read four products' own lessons and five surfaces**. It builds no product
and took no rule from them, but the wall of L1701 is around the tree a session starts in, not around
what a session that writes a general case must go and read. Whoever writes the next one will read
them too.

## The start text, before and after

`./check --start` on this branch with no product: 3,988 characters before (fifteen lessons of practice,
two questions asked before), 3,701 after (sixteen lessons, one question). `CLAUDE.md` is unchanged at
11,483 bytes.

**What a new product's session was asked before and is not asked now:** where the dates of a record
come from. **And, with it, something nobody ruled on:** when a thing is overdue. The question that
left held both; the lesson holds the first. A new product whose things fall due must be asked when, as
its own question, with nothing offered.

## Lessons: 1 added, with a case

| Lesson | State | Case first |
|---|---|---|
| L1801 the day something is recorded comes from the server's clock; no form asks for it | candidate | yes: seen failing on five products for want of the surface part, in scratch copies; one commit with the lesson, 18d17fe |

Changed on a case that failed, each saying so in its file or its first lines: the case of L1506 and
the check (every record a ruling names), the case of L1102 and `bring` (an emptied folder).

## The check at the end

`./check` passes on the base:

> lessons 41 · in force 25 · not in force 16 · with a case 35 · prose only 6 · cases run 19 · cases not run 19 · product: none · product 0 lines · cases in force 2267 lines · at the start of a session CLAUDE.md 11483 bytes and 3701 characters from the hook (3701 with no product) · 37 s

`./check --selftest`: accepted 10 of 10 right trees, refused 42 of 42 wrong trees.

States, 41 lessons: local 21, candidate 7, common 13, retired 0. Before this run, 40: candidate 6.

## Decided by the session and not asked, for the person to overrule

1. **`web pages` for L1801**, and no new label.
2. **The surface part `recorded` and its five pieces**, and that the case measures only what the
   surface names. A record a surface leaves out is not tried.
3. **What counts as an input for a day**: one of type `date` or `datetime-local`, or one named `day`,
   `date`, `today`, `when`, `created`, `recorded` or as a field the surface says a day is kept in. A
   day typed as plain text under another name is not seen.
4. **`chosen`**: that a day a person chooses must be named by the surface to be allowed, and that the
   canteen's "which day's totals to show" is named there too, though it is a day to look at and not
   one still to come. The case measures nothing about a chosen day.
5. **A day with a time counts by its day** (the pet shop's `at`).
6. **A product that cannot be started on another day is measured on the machine's own**, and passes.
   Read more strictly, the pet shop could not be measured at all.
7. **That keeping no day is not a failure.** The pet shop's appointments, voids and cancellations.
8. **The surfaces of five products were written by this run**, by driving each build over HTTP. No
   product's source was read. Their builders have not seen these parts.
9. **The pet shop's branch was pushed to**, though the instruction said to change no product. What
   changed is `own/surface.json`, which is what the cases may know of it, not the product or a lesson
   of it; without the part its try would have failed on L1801 for want of anything to measure, and the
   finding would rest on a run by hand nobody could repeat. If that reading is wrong, the commit
   abf6f5c is the thing to take back.
10. **Four more product branches were pushed to.** The instruction allowed it where the branches could
    not honestly be left alone; the instruction is the coordinating session's and not the person's,
    and the judgement that they could not was this session's. Why is above.
11. **The tool hire's branch was brought to the new layout**, by the branch's own older `bring`. The
    other four were not.
12. **The four lessons went back to local**, as run 015's eighteen did, and their lines and cases were
    left whole, though each line still says "the server sets every date".
13. **The half of the old question about what is due and overdue was dropped with the file**, not kept
    as a narrower question. The instruction said the question leaves; nothing ruled on the half.
14. **The answer kept under "who uses it" was left as written**, though it says "the three later
    products also say no login" and there are now four later ones.
15. **`## Ruled` keeps one first line**, `no · on N products`, N the products it was last ruled on, and
    the lines under it say each ruling and its record; and the check requires each record.
16. **The `./bring` defect got a case and a fix and no lesson of its own.**
17. **A product on pages that records nothing** was given no way to say so in its surface. None exists.
18. **The cards were carried to the base by hand** from scratch trees where `./check --card` wrote
    them. They are what the check requires where each product is: the five tries passed on them.
19. **The handoff's bullet on what run 017 left owed** was marked done and otherwise left as written.
20. **One commit for the lesson, its case, the cards and the precedent**, not the case first in a
    commit of its own: on the base it fails for want of a product either way.

## Time and sub-agents

No sub-agent was used. The minutes are in the measures.

## What was not verified

- **The person has seen none of this**: not L1801's file, its label, its case, the surface parts, the
  pet shop's finding, or the commits on the product branches.
- **Whether L1801 is what was ruled.** The sentence is copied from the rulings file. The reason, the
  label, what is left alone and what the case measures are this run's reading.
- **Every record of every product.** The case tries what each surface names: eleven records over five
  products. The canteen's pay-out and the void of a top-up, the tracker's start, cancel, reopen and
  note, the tool hire's damaged and lost, the library's renewal and a copy marked lost are not named.
  The four products' own cases measure some of them.
- **The pet shop on another day.** It has no way to be started on one.
- **A sixth product writing the part `recorded` from the case's words alone**, with no other surface
  to look at.
- **The other four product branches in the new layout.** Only the tool hire's was brought to it.
- **The product branches after the base's last commit.** The tries ran on 49deee1; the base's last
  commit adds this record and the handoff and changes no case, lesson or tool. The tool hire's branch
  holds the base as of 49deee1, without this record.
- **No real session was started on this tree.**
- **Tokens**: what `./check --tokens` read in this session's transcript before the last commit, 45 answers of the model; not a bill, and without the turn that wrote them here and pushed.
