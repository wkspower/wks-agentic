# Run 015 — rulings

- **Prompt:** none under `prompts/`. This run changes the base and builds no product.
- **Branch:** `run/015-rulings`, 2026-11-26, started from `c2e3435`, the base with the rulings
  file and card 6's eight lessons already common.
- This record was begun with the run's first lesson, as L1101 asks, and written in full at the end.

## Measures
- questions asked: 0
- of them as precedent to confirm: 0
- defects found by looking, every case passing: 0 · one defect in this run's own case was found by a try, and one finding about the pet shop by a case; both are below, and neither was found by looking
- minutes, first command to last commit: 28 · by the transcript's clock, 13:23 to 13:52 UTC, the tries included
- tokens in, not from cache: 86
- tokens written to cache: 253534
- tokens read from cache: 10797272
- tokens out: 95788

The tokens are what `./check --tokens` read in this session's transcript before the last commit:
45 answers of the model. They leave out the turn that wrote them here and committed.

## Whose words are whose

The instruction came as an automated notice that says of itself: "This message is written by
the coordinating session, not by the person." The person's rulings are in
`rulings/2026-11-26-first-queue.md`, written by the session that heard them. This run read that
file and heard nothing. **No line written in this run says the person accepted, read or decided
anything**: where the tree records that a ruling was made, it names that file and stops (L0037,
L1506).

**Owed by the coordinating session:** the line `Accepted as common:` in the state of L1501,
L1502, L1503, L1504 and L1505, each saying what the person saw and how they said it. Each of the
five files says so under `## State`. Until then they are candidates; `./check` refuses nothing
about them and counts none of them common.

The session had the text "Lessons at the start of this session" from the hook before its first
action: run 015, L1501 next, no product, four labels of practice with nine lessons, four
products by count, seven questions asked before.

## What was done

| Card | Ruled (see the rulings file) | Lesson | Label | Case | The question in `precedent/` |
|---|---|---|---|---|---|
| 1 corrected, never removed | yes, narrowed | L1501 | `web pages` | `cases/1501-*` | removed |
| 2 a table of bounds | yes | L1502 | `web pages` | `cases/1502-*` | removed |
| 3 what the lists show | yes | L1503 | `web pages` | `cases/1503-*` | removed |
| 4 one click or a question page | yes | L1504 | `web pages` | `cases/1504-*` | removed |
| 5 who uses it | no | none | | | stays, with `## Ruled` |
| 6 the eight of practice | yes | done before this run | | | |
| 7 a sale is voided whole | yes | L1505 | `money` | `cases/1505-*` | removed |

Each sentence is the one the rulings file gives under "As ruled": the card's for 2, 3, 4 and 7,
and for card 1 the narrower one, with nothing about marking what is no longer used.

Two more lessons, both `always`, about rulings themselves:

- **L1506**, with a case: a question that was ruled on says so where it is kept.
- **L1507**, prose: the form of a card. It is the answer to "one thing to settle", below.

### Why these labels

Card 7 is under `money`, as the card and the instruction say. For the other four the instruction
asked what the four products have in common that makes the rule apply.

All four chose the same three labels, so any of them would put the rules in force. What the
rules are *about*: L1502 is about what a person types into forms; L1503 about what a page shows
of a long list; L1504 about buttons on lists, second pages and addresses; L1501 about what was
typed, corrected through a form. The label whose other lessons are about those same forms and
lists is `web pages` (L0012, L0014 and L0035 on forms; L0026 and L0042 on lists). `local web
server` is about requests and connections, and `python stdlib and sqlite on localhost` about
what the product is built on: a product on another database would lose the rules for no reason.

A new label for "keeps records that people enter" would be truer for L1501 and L1503: a page
with a form and nothing kept has nothing to correct and no list that grows. It was not made,
for one reason: no product declares it and this run touches no product's branch, so the rule
would have been in force for none of the four whose answers are its only evidence, and
`./bring --try` would have run none of the new cases. The cost of the choice is said in the
handoff under "Not yet decided": `web pages` now brings nine lessons, and a product with pages
and no records would have to say so in its surface.

### The cases, made general from the products' own (L0024)

Each reads a new part of the product's surface and names no product. Each was written and run
before any surface had its part, and failed in words ("the surface of this product has no part
'corrected' …: nothing was measured"), five of five. They were then committed together with the
surfaces and the lessons in `76ce3fa`: the failing state was seen and not committed apart.

| Case | Reads from the surface | Measures | Wrong variants |
|---|---|---|---|
| 1501 | `corrected`: the rows, each with its form and what is then stored | the form arrives holding what is stored; the correction is stored on that row and no other; five ways of removing each row are refused and the record holds every row it held | a correction accepted and not stored; a row can be removed |
| 1502 | `bounds`: the product's own lesson, which row each typed input goes by, a value inside and outside each | the lesson holds one table `Input / Bound`; every input typed into on the pages of `examples` has a row; inside is taken and stored, outside refused and nothing stored | outside its bound, made to fit and stored; an input with no row |
| 1503 | `lists`: what `grows`, what is searched, what is `open`, or a sentence saying the product has none | 205 entered: 200 shown, the latest, and the number said; a search shows 200 that match and says 205; 205 open all shown; the export holds all | the export cut to what the page shows; the number not said; a row shown that is not among the latest |
| 1504 | `clicks`: `one` for a change that is one click, `asks` for an undoing of money | the list has the button; opening the address is refused and changes nothing; one post makes the change. The undoing is a link to a page that shows the record, changes nothing when opened, and has one form | opening makes the change; a question page before one click; opening the question undoes; undone by a button on the list |
| 1505 | `money`: `price`, `sale` and the new `void` | the amount is the server's whatever the form sends; four addresses that would edit a sale are refused; a void marks the sale and changes nothing else of it; a second void is refused; the sale stays on record | voided twice; a voided sale leaves the record; the amount the form sent; a sale can be edited |

What each measured on each product's build, the case run by hand against the build of that
branch with its surface (`SHOP=… SURFACE=…`), checks passed and wrong variants refused:

| Case | pet shop | school library | school canteen | maintenance requests |
|---|---|---|---|---|
| 1501 | 44, 2 of 2 | 32, 2 of 2 | 31, 2 of 2 | 43, 2 of 2 |
| 1502 | **fails**, see below | 86, 2 of 2 | 112, 2 of 2 | 93, 2 of 2 |
| 1503 | 211, 3 of 3; no search, nothing open | 834, 3 of 3 | 422, 3 of 3; nothing open | 425, 3 of 3 |
| 1504 | 23, 4 of 4 | 31, 2 of 2 | 31, 4 of 4 | 40, 2 of 2 |
| 1505 | 17, 4 of 4 | not in force | 17, 4 of 4 | not in force |

**The mark was not made a rule, and nothing looks for it.** Case 1501 passes on the pet shop,
which has none, and on the three that have one.

### A finding for the person: the pet shop does not meet L1502

The pet shop's table of bounds (in `lessons/0025-pet-shop-bounds.md`) has nine rows and none for
the day of an appointment, which is the one thing a person types into on its pages that the
table does not speak of. The rule as ruled says every input has a stated bound, all of them in
one table.

- The build does bound it. Sent to the build of `run/005-labels`: `2099-06-01` and `9999-12-31`
  taken; `1999-01-01`, `2026-13-45`, `tomorrow`, an empty date, `99999-01-01` and `2099-6-1`
  refused. So: a real date written YYYY-MM-DD, not before today. The bound exists and is not
  stated.
- It was known as an open point before it was a rule: "A stated bound for the booking date
  (L0025 has no row for it)" is under "Not yet decided" in the handoff.
- With the date set aside in a scratch copy, the same case passes on the pet shop: 81 checks,
  2 of 2 wrong variants refused. The date is the whole of the failure.
- **Nothing was changed.** Not the product, and not L0025: what the bound of that date is, is
  the person's to decide, and L0011's hours are on the list of things not to be changed until
  they bring it up. A row in L0025's table and one line in `surface/pet-shop.json` close it.

The time of an appointment, the method of payment and the customer, pet and product of a form
are chosen from a list and are not counted as typed. That reading of "input" is this run's
(decision 6 below); read the other way, all four products would fail, each for its choices.

### The eighteen lessons of products

L0010, L0016, L0017, L0020, L0021, L0025 of the pet shop; L0030 to L0033 of the library; L1204,
L1205, L1207, L1208 of the canteen; L1304, L1307, L1308, L1309 of the tracker. Each stays, with
its line, its reason, its source and its case untouched, and in force for its product. In each,
the state went from `candidate · asked before: NAME` to `local · carried by: L15NN`, with one
paragraph under it: which question it answered, that the ruling is in the rulings file, which
lesson of practice now carries the rule, and what this lesson keeps that is its business's
alone (its numbers, its names, its marks). L1204 answered two questions and names two lessons.

They are local again because of what L1402 says a product's own candidate is: an answer to a
question in `precedent/`. The question is gone; what the lesson still holds, only that product
holds.

### Card 5, ruled no

`precedent/who-uses-it.md` has a section `## Ruled`: `no · on 4 products`, then the rulings
file, and that it is not to be proposed again on those four answers. It is asked of a new
product exactly as before. `./check` and `./check --states` print:

    precedent 'who uses it': 4 products (pet shop, school library, school canteen, maintenance requests) · ruled no on 4: not to be proposed again until another product answers it

When a fifth product answers it, the line ends "1 more answered since": new evidence, and the
only ground for a card (the case of L1506 plants that).

## The start text, before and after

`./check --start` on this branch with no product:

| | Characters | Holds |
|---|---|---|
| Before (`c2e3435`) | 4,843 | 9 lessons of practice under 4 labels; 4 products by count; 7 questions asked before |
| After | 3,778 | 14 lessons of practice under the same 4 labels; 4 products by count; 2 questions asked before |

1,065 characters fewer. Five questions with their answers and their products left (about 2,000
characters) and five lesson lines arrived (about 900). `CLAUDE.md`, which every session also
reads, went from 9,214 bytes to 10,417: two `always` lessons, a row for `rulings/` and three
lines on what a session does. The two added up, bytes and characters: 14,057 before, 14,195 after. The saving at the
start was spent on the rules about rulings.

**What a new product's session was asked before and is not asked now**, because the answer is
a lesson in force once it chooses `web pages` or `money`:

1. Can a record be corrected after it is entered, and can anything be removed?
2. What may each input hold, and what is refused? (the principle)
3. What do the pages show when there is a great deal to show?
4. Does an action on a list ask first, on a second page, or is it one click?
5. Can a sale be changed or undone once it is recorded? (a product that sells)

**What it is still asked**, as precedent with the earlier answers shown: who uses it (4
products; ruled no, so it stays a question), and where the dates of a record come from (3
products; never had a card).

**What it must still ask, because it is the product's own**: the numbers of its bounds, which
of its records can be corrected and whether it marks what is no longer used, which lists it has
and what a search looks in, which changes of state there are. Runs 006, 012 and 013 asked 14,
15 and 16 questions, four of each on what is now practice, by their records. That a fifth product asks about four fewer is a prediction, not a
measure; the handoff says what to count.

With a product in the tree the text is that product's lessons in force, now with four or five
more lines: 3,862 characters for the pet shop, 4,023 for the library, 4,722 for the canteen,
4,433 for the tracker (from the tries).

## One thing to settle: a ruling given on a summary, narrowed, with an "ok" that meant the opposite

Yes, the cards should change, and the change is L1507. The tree changes by that one lesson and
nothing else.

What went wrong, from the rulings file, and what in the card caused it:

| What happened | Cause in the card | What L1507 changes |
|---|---|---|
| The person ruled on a table of one-line rows, not on the cards. Card 6's row named eight lessons as four and "so on". | A card of run 014 is a sentence and four paragraphs: too long to show seven of. So a summary was shown, and the summary is what was ruled on. | The card is six short lines, the first of them the sentence that would be written. It is shown whole. Lessons that exist go one to a card. |
| Card 1's yes was asked again and narrowed. | One card, two claims, unequal evidence: four products for "never removed", three for the mark. The card said itself that a yes would fail the pet shop. | One claim to a card. A part that fewer products met is its own card. |
| "7. ok" stood beside the view "not yet" and had to be asked again. | Three answer words in use (yes, no, ok), and a view in a word of its own. "ok" assents, and there were two things to assent to. | Two words, `accept` and `keep asking`, for the answer and for any view shown. Anything else is asked again before a line is written. "Yes with a change" is not an answer: the card is rewritten and shown again. |

It is prose: whether a sentence holds one claim is a judgement, and what a person was shown
happens in another session. The part a machine could check, that a recorded answer is one of
the two words, needs cards kept as files a program reads; that is the medium the coordinating
session has left for later, and it was not built. The existing rulings file was not touched:
it is the record of what happened, in the words used.

## Lessons: 7 added, 6 with a case

| | With a case | Prose only |
|---|---|---|
| From the rulings, on the coordinating session's instruction | L1501, L1502, L1503, L1504, L1505 | |
| From the instruction, about rulings | L1506 | L1507 |

- `76ce3fa`: all seven, the six cases, the four surfaces, the check, the eighteen product
  lessons, five files out of `precedent/` and one ruled. Case first in the working tree for all
  six (each seen failing: five for want of a surface part, 1506 with "0 questions ruled no and 0
  ruled yes in this tree: nothing was measured"), and one commit.
- `2849438`: **a defect in this run's own case, found by a try.** The first four
  `./bring --try` all failed on `cases/1506`: it read the start text of the tree it ran in,
  and with a product in the tree the hook prints that product's lessons and no precedent. It
  now reads the start text in a copy with no product, as the case of L1403 does. No lesson:
  L0001 and L0038 already say what a case must do, and this was a wrong test of a right tree.
- A slip in the check itself, caught by the first whole `./check` and never committed: a name
  used twice in one function.

`./check` learned: `## Ruled` in a file of `precedent/`, and two clauses on the first line of a
state, `carried by:` and `was asked:`. Six wrong trees are in the case of L1506;
`./check --selftest` is as it was.

## Check at the end

    lessons 71 · in force 23 · not in force 48 · with a case 61 · prose only 10 · cases run 17 · cases not run 47 · product: none · product 0 lines · cases in force 1870 lines · at the start of a session CLAUDE.md 10417 bytes and 3778 characters from the hook (3778 with no product) · 23 s

`./check --selftest`: accepted 8 of 8 right trees, refused 37 of 37 wrong.

States, 71 lessons: local 45, candidate 18, common 8, retired 0. Before this run, 64: local 25,
candidate 31, common 8. Eighteen went from candidate to local, five candidates and two locals
were added.

## The four products against this tree (`./bring --try`)

Each ran this tree's whole check with that branch's product in a scratch copy and kept nothing.
All four were tried on `2849438`; the final tree differs from it by this record and the handoff.

| Branch | Product | Result | In force | Cases run | Time |
|---|---|---|---|---|---|
| `run/005-labels` | pet shop | **does not meet it**: `cases/1502` fails, the input `date` has no row in the table of L0025; nothing else fails | 46 lessons | 42 | 80 s |
| `run/010-library-rebuild` | school library | meets what is here | 43 | 39 | 105 s |
| `run/012-canteen-pos` | school canteen | meets what is here | 45 | 41 | 91 s |
| `run/013-maintenance-requests` | maintenance requests | meets what is here | 44 | 40 | 100 s |

Before this run the four ran 36, 34, 35 and 35 cases (run 014's record): six more for the two
that take money, five more for the others.

A first round on `76ce3fa` failed for all four on `cases/1506`, for the defect in that case told
above, and for the pet shop on `cases/1502` as well.

No product's branch was touched.

## Decided by the session and not asked, for the person to overrule

1. **`web pages` for L1501 to L1504**, and no new label. The reasons and the cost are above.
2. **The five questions were removed from `precedent/`**, not kept there marked yes. What each
   was is in its lesson's Source and on the first line of its state. So `precedent/` holds only
   what is still asked.
3. **The eighteen product lessons went back to local.** Read the other way they would stay
   candidates of a question that no longer exists.
4. **Their lines and their cases were left whole**, though each line still says the general
   rule and each case still measures it. Cutting them down is a change to a product's
   specification with no evidence from outside; it is on the handoff's list.
5. **`was asked:` and `carried by:`** on the first line of a state, and `## Ruled` with
   `no · on N products`, as the way the tree records a ruling's effect; and that a later answer
   reopens a no.
6. **What an input is, for L1502**: what a person types (text, date, textarea), not what is
   chosen from a list or hidden. And that every row an input goes by must be tried, inside and
   outside.
7. **The pet shop's failure was left failing.** The surface could have set the date aside; it
   does not.
8. **What the general cases do not measure**: the mark (not ruled); the order of a list and
   which 200 a search shows first; every edge of every bound; what a void gives back. The
   products' own cases do.
9. **The removals tried by case 1501** are five addresses a builder might add, as the products'
   own cases tried. An address nobody thought of is not found.
10. **A product with a part `money` must name an undoing that asks; one without must name
    none.** That is how case 1504 reads "undoing a record of money" without knowing a product.
11. **The surfaces of four products were written by this run**, from their own cases and by
    driving each build over HTTP. No product's source was read. Their builders have not seen
    these parts.
12. **L1507 and its two words**, and that the existing rulings file is not rewritten into them.
13. **L1506 and L1507 are `always`**, being about how the work is done; `CLAUDE.md` grew by
    1,203 bytes.
14. **L0008's line was not changed**, though L1502 now says for every product what its second
    half says for those with money.
15. **The handoff's list for the fifth product was rewritten**, and run 014's kept under it.
16. **One commit for lessons, cases and surfaces**, not the cases first in a commit of their own.

## Not verified

- **The person has seen none of this**: not the five sentences as lesson files, the labels, the
  cases, the pet shop's finding or L1507.
- **Whether the five lessons are what was ruled.** Each sentence is copied from the card as the
  rulings file points to it. The reasons, the labels and what each case measures are this
  run's reading. In particular card 2's "in the product's own lesson" is taken to mean a table
  `| Input | Bound |` in one lesson file, which is how all four wrote it.
- **No real session was started on this tree.** That a new product's session is given the 3,778
  characters and asks fewer questions is the next run's to show.
- **The general cases on a fifth product.** They were shaped on four products that one model
  built from one another's recommendations; the surface parts may not fit a product unlike them.
- **The pet shop's cases on its own branch** are those of run 005 and were not run; the tries run
  this tree's cases against its build.
- **Tokens**: the transcript and not a bill, as run 014 says. This run used no sub-agent.
