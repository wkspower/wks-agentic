# Run 014 — separate and measure

- **Prompt:** none under `prompts/`. This run changes the base and builds no product.
- **Branch:** `run/014-separate-and-measure`, 2026-11-26, started from `b785c21`, the base after
  runs 012 and 013 were brought, with no `product/`.
- This record was begun with the run's first lesson, as L1101 asks, and written in full at the end.

## Measures
- questions asked: 0
- of them as precedent to confirm: 0
- defects found by looking, every case passing: 0 · two older cases failed on the first whole check and are named below; nothing was found by looking
- minutes, first command to last commit: 29 · by the transcript's clock, 12:25 to 12:54 UTC, the six minutes of the tries included
- tokens in, not from cache: 106
- tokens written to cache: 230848
- tokens read from cache: 12103053
- tokens out: 108722

The tokens are what `./check --tokens` read in this session's transcript before the last commit:
54 answers of the model between 12:25 and 12:53 UTC. They leave out the turn that wrote them here and committed.

## How the instruction arrived, and whose words are whose

As an automated notice, which says of itself: "This message is written by the coordinating
session, not by the person." The person's own words, as that notice reports them, are two: of a
set of proposals by four agents that had not read this repository, "it seems to be the right
track"; and "totally agreed" to the coordinating session's plan to do a first step called
"separate and measure" here, as a transitional home, with the medium left for later. Everything
else in the instruction is the coordinating session's: the two kinds of lesson, the four states,
the five things to do, what is not in this run. No lesson of this run says the person decided,
read or accepted more than those two sentences (L0037).

That four agents converged on the proposals is agreement between agents of one model (L0003).
This run took the instruction as its ground, not the convergence.

The session had the text "Lessons at the start of this session" from the hook before its first
action: run 014, L1401 next, no product, eight labels and the 43 lessons they bring, L0005 to
L1309. It asked the person nothing: there was no product to ask about, and the instruction left
what it left open to the session by name.

## What was done, and for each thing whether it is the idea or this medium

| | The idea | This medium |
|---|---|---|
| **Separate** (L1401) | A product's own lessons are its specification, with one owner, and are not put in front of another product. A new product is told that the others exist and how much each holds. | A product is named by the `label` of its file under `surface/`; a lesson is a product's own when every label it carries is such a name. `./check --start` prints, with no product, practice in full and each product as a name and a count. The lines still share `LESSONS.md`. |
| **State** (L1402) | Four states; a state comes from events (a person's answer, a defect, a case that failed), of which products; only a steward's ruling makes a lesson common. | A section `## State` in each lesson's file: the state on its first line, then `- who: how` for each that met it. `./check` refuses what the events do not carry, and `./check --states` counts. |
| **Precedent** (L1403) | When rules stop travelling between products, the fact that a question was answered, by how many and how, still travels, as evidence for the person. | One file per question in `precedent/` (its question, its answer). The products that answered are counted from the lessons that name it. Printed in the start text with no product. |
| **Measure** (L1404) | Each run states the same few numbers apart from its prose, and an empty place where it has none. | `## Measures`, eight lines, in every `runs/NNN-*.md`; `./check --measures`; `./check --tokens`, which adds up the `usage` in Claude Code's transcript of the session. |
| **The queue** | A steward rules on candidates from cards that show the evidence. | Seven cards in this record, below. Nothing reads them. |

Built and not asked for by name: `./check --states`, `--measures` and `--tokens`. Each is how
the check shows what it reads; none is needed by a session to work.

Not built: anything that moves a candidate to common, versions, pinning, proposals, upgrade
offers; nothing touches a product's branch; `bring` is unchanged.

## The text a new product's session is given, before and after

| | Characters | Holds |
|---|---|---|
| Before (`b785c21`, on this branch) | 8,865 | 8 labels and the 43 lessons they bring: 9 of practice, 34 that are one product's own |
| After | 4,856 | 4 labels of practice and their 9 lessons; 4 products, each a name and a count; 7 questions asked before, each with who answered and how |

The instruction gives 8,814 for before; the difference is the line that names the run and its
branch, which is longer here. The check's summary line counts the same text as 8,861 and 4,856.
A fifth product with nine lessons of its own adds 29 characters (measured by the case of
L1401). Of the 4,856, 1,225 are the nine lessons of practice, 246 the products and 2,727 the seven
questions: precedent is now more than half the text, and it grows with questions, not with
products. `CLAUDE.md`, which every session also reads, went from 7,143 bytes to 9,214:
four `always` lessons and two paragraphs on what a session does.

With a product in the tree the text is what it was: the lessons in force, every other label
with its count. For the pet shop on this tree, 3,049 characters.

## The state of every lesson, from the record

The rule, applied the same way to all 64 (it is L1402's):

- An **event** is, of one product: the person's answer for it, a defect found in it, or the
  lesson's case failing on its build. A case passing on a first build is not an event.
- The person's "Ok" or "Accepted" to a label, offered with the lessons it brings, is that
  product's answer for each lesson then under the label.
- **Local**: the events of one product, or of the scaffold alone. **Candidate**: of two or more;
  or, for a product's own lesson, the same question answered by another product, which is a
  question in `precedent/`.
- **Common** needs a ruling as common on record. There is none, for any lesson: what the record
  holds is the person accepting lessons as lessons on 2026-11-19 and 2026-11-20, "from a
  one-line summary", when the state did not exist. This run did not read that as a ruling.
- **Retired**: none. L0015, L0018 and L0022 were folded into L0026 in run 005, on the person's
  decision, and have had no line since.

| | local | candidate | common | retired |
|---|---|---|---|---|
| `always`, 21 | 15 | 6 | 0 | 0 |
| practice under a label, 9 | 1 | 8 | 0 | 0 |
| one product's own, 34 | 9 | 25 | 0 | 0 |
| all, 64 | 25 | 39 | 0 | 0 |

| Lesson | Kind | State | Met by (events) | Answers the question |
|---|---|---|---|---|
| L0001 | always | candidate | pet shop, school library, maintenance requests |  |
| L0002 | always | local | pet shop |  |
| L0003 | always | local | pet shop |  |
| L0004 | always | local | pet shop |  |
| L0013 | always | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0019 | always | candidate | pet shop, school library |  |
| L0023 | always | candidate | pet shop, school canteen, maintenance requests |  |
| L0024 | always | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0034 | always | local | school library |  |
| L0037 | always | candidate | pet shop, school library |  |
| L0038 | always | local | the scaffold |  |
| L0039 | always | local | the scaffold |  |
| L0040 | always | local | the scaffold |  |
| L0041 | always | local | the scaffold |  |
| L1101 | always | local | the scaffold |  |
| L1102 | always | local | the scaffold |  |
| L1310 | always | local | maintenance requests |  |
| L1401 | always | local | the scaffold |  |
| L1402 | always | local | the scaffold |  |
| L1403 | always | local | the scaffold |  |
| L1404 | always | local | the scaffold |  |
| L0005 | own: pet shop | candidate | pet shop | who uses it |
| L0006 | practice: python stdlib and sqlite on localhost | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0007 | practice: local web server | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0008 | practice: money | candidate | pet shop, school canteen |  |
| L0009 | own: pet shop | local | pet shop |  |
| L0010 | own: pet shop | candidate | pet shop | a sale is voided whole |
| L0011 | own: pet shop | local | pet shop |  |
| L0012 | practice: web pages | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0014 | practice: web pages | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0016 | own: pet shop | candidate | pet shop | one click or a question page |
| L0017 | own: pet shop | candidate | pet shop | corrected, never removed |
| L0020 | own: pet shop | candidate | pet shop | one click or a question page |
| L0021 | own: pet shop | candidate | pet shop | what the lists show |
| L0025 | own: pet shop | candidate | pet shop | a table of bounds |
| L0026 | practice: web pages | candidate | pet shop, school library, school canteen, maintenance requests |  |
| L0027 | own: school library | candidate | school library | who uses it |
| L0028 | own: school library | local | school library |  |
| L0029 | own: school library | candidate | school library | the server sets every date |
| L0030 | own: school library | candidate | school library | one click or a question page |
| L0031 | own: school library | candidate | school library | corrected, never removed |
| L0032 | own: school library | candidate | school library | what the lists show |
| L0033 | own: school library | candidate | school library | a table of bounds |
| L0035 | practice: web pages | candidate | school library, school canteen, maintenance requests |  |
| L0036 | own: school library | local | school library |  |
| L0042 | practice: web pages | candidate | school library, school canteen, maintenance requests |  |
| L1201 | own: school canteen | candidate | school canteen | who uses it |
| L1202 | own: school canteen | local | school canteen |  |
| L1203 | own: school canteen | local | school canteen |  |
| L1204 | own: school canteen | candidate | school canteen | one click or a question page; a sale is voided whole |
| L1205 | own: school canteen | candidate | school canteen | corrected, never removed |
| L1206 | own: school canteen | candidate | school canteen | the server sets every date |
| L1207 | own: school canteen | candidate | school canteen | what the lists show |
| L1208 | own: school canteen | candidate | school canteen | a table of bounds |
| L1209 | practice: local web server | local | school canteen |  |
| L1301 | own: maintenance requests | candidate | maintenance requests | who uses it |
| L1302 | own: maintenance requests | local | maintenance requests |  |
| L1303 | own: maintenance requests | local | maintenance requests |  |
| L1304 | own: maintenance requests | candidate | maintenance requests | one click or a question page |
| L1305 | own: maintenance requests | candidate | maintenance requests | the server sets every date |
| L1306 | own: maintenance requests | local | maintenance requests |  |
| L1307 | own: maintenance requests | candidate | maintenance requests | corrected, never removed |
| L1308 | own: maintenance requests | candidate | maintenance requests | what the lists show |
| L1309 | own: maintenance requests | candidate | maintenance requests | a table of bounds |

For an `always` lesson "who met it" is the product in whose run the event happened, or "the
scaffold" when it came from an instruction about the method. That stretches the word product,
and is said here and not hidden.

### What the table shows that was not expected

- **Nothing is common.** Twenty-one lessons are in force for every session and nine more for
  every product that chooses their label, and not one has passed the gate the states describe,
  because the gate did not exist. The nearest thing on record is the person's acceptance of
  L0005 to L0036 from one-line summaries. Card 6 puts the eight candidates of practice to the
  steward as they stand.
- **In force for four products, met by one.** L1209 (a silent connection holds nobody up) is
  local: one defect, in the canteen. Its case passes on the other three, none of which was asked.
  L0034 and L1310 are `always` and local in the same way.
- **In force everywhere on one product's events.** L0002, L0003 and L0004 rest on the pet shop
  runs of 2026-11-18 and nothing since: every later run followed them and none met them again.
- **L0042 has the strongest record of any lesson and nobody has seen it.** Three products met
  the same defect apart. The person has not read it.
- **Twenty-five of the 34 lessons that are one product's own answer a question another product
  also answered.** Only nine are a business's alone (stock, grooming slots, loan limits, class
  spelling, how a sale is paid, a balance, a request's place, its states, its worker). Most of
  what looked like four specifications is seven questions answered four times.
- **A general label was no protection, and neither was a product's.** L0042 came back twice
  because it sat under `school library`. After this run a mistake recorded in a product's own
  lesson is not shown to the next product at all. That is the price of the separation, and the
  handoff names it as the thing to watch.

## The first queue for the steward: seven cards

Nothing here is promoted. Each card can be ruled on by itself: **yes**, **no**, or **yes with a
change**. A ruling is recorded as L0037 asks (what was seen, how it was said) in the lessons it
names. What a yes would write is said on each card; no tool writes it, and this run built
nothing that acts on one.

For cards 1 to 5 and 7, a yes means: one new lesson of practice with the card's sentence and a
case made general from the products' own cases (L0024), tried on all of them with
`./bring --try`; a new product is then given it as a lesson in force when it chooses the label,
and is not asked. Each product's own lesson stays, holding what is that business's alone (its
numbers, its names). A no leaves it as precedent: asked each time, with the earlier answers
shown.

The same evidence stands behind all of cards 1 to 5: the later products were each asked "the
same here?" with the earlier answer as the recommendation, and the person answered a whole
round with one word. Four answers alike are four businesses offered one recommendation, not
four independent decisions.

### Card 1 — corrected, never removed
- **The sentence:** What a person typed can be corrected, and nothing is ever removed: what is
  no longer used is marked so, stays on its pages and in the export, and is brought back the
  same way.
- **Events:** L0017, the person's answer in run 002 ("Edit customers and pets, no removal"),
  kept in run 004; L0031, answer 11 of run 006; L1205, answers 5, 6 and 9 of run 012; L1307,
  answer 11 of run 013. The three later ones were asked with the earlier answer recommended.
- **Products that met it:** 4 of 4. The pet shop has no mark for "no longer used"; the other
  three do (lost, left, inactive).
- **A yes changes:** one question fewer for every new product (runs 006, 012 and 013 each asked
  it). The mark would become practice, which the pet shop does not have: its build would fail
  the general case, or the sentence loses its second half.

### Card 2 — a table of bounds
- **The sentence:** Every input has a stated bound, all of them in one table in the product's
  own lesson, and what is outside it is refused.
- **Events:** L0025, the person's answers 6 and 13 in run 001, the table seen and kept in run
  002; L0033, answer 13 of run 006; L1208, answer 14 of run 012; L1309, answer 14 of run 013.
  In each of the three later ones the builder added rows the answer did not list.
- **Products that met it:** 4 of 4. L0008 already says "every input has a stated bound" for
  products that take money.
- **A yes changes:** the question "what are the bounds?" stops being a question of principle;
  the numbers are still asked, because they are each product's own. It moves half of L0008 from
  `money` to every product. Fewer questions only if the builder may propose the table and show
  it, which is what happened three times.

### Card 3 — what the lists show
- **The sentence:** A list that only grows shows its latest 200 and says how many there are; a
  search shows the first 200 matches and says how many; what is still open is shown in full;
  `/export.json` holds everything.
- **Events:** L0021, the person's answer 3 of 3 in run 004 ("Enough"); L0032, answer 12 of run
  006; L1207, answer 13 of run 012; L1308, answer 13 of run 013.
- **Products that met it:** 4 of 4 for the latest 200 and the export; 3 for search; 2 for "open
  in full". The pet shop's "appointments before today are on no page" is in the same lesson and
  is owed a second look by the person; it is not in the sentence.
- **A yes changes:** one question fewer. The number 200 becomes practice, which nobody has
  questioned and nobody has tested against a real business's volume.

### Card 4 — one click or a question page
- **The sentence:** Undoing a record of money asks first, on a second page that shows it; every
  other change of state is one click on the list, with no question page; and opening an address
  changes nothing.
- **Events:** L0016, the person's answer 3 of 4 in run 002 ("Confirm on a second page");
  L0020, answer 1 of 3 in run 004 ("One click"); L0030, answer 10 of run 006; L1204, answers 8
  and 10 of run 012; L1304, answer 10 of run 013.
- **Products that met it:** 4 of 4. Two take money and both ask before a void; that a top-up's
  void asks too was the canteen builder's.
- **A yes changes:** one question fewer. The line between the two halves ("a record of money")
  is this run's reading of five answers; the person never drew it.

### Card 5 — who uses it
- **The sentence:** The product is for the business's staff, at one desk or till, on one
  machine: no login, and nothing its public touches.
- **Events:** the first question of every round. L0005 (run 001), L0027 (run 006), L1201 (run
  012), L1301 (run 013), each among the answers the person accepted in one word.
- **Products that met it:** 4 of 4. The three later ones say "no login" in so many words; the
  pet shop says "for staff" and "no online shop for customers".
- **A yes changes:** this is the frame of everything built here (L0006 and L0007 rest on it), so
  a yes mostly writes down what is assumed. It would stop being asked, and a product that is
  for the public would have to say so against practice. Not one of the four families the
  instruction named: this run read it out of the four scope lessons.

### Card 6 — what it is built on: the eight candidates of practice
- **The sentence:** none new. The lessons as they stand: L0006 (one way in, Python's standard
  library and one SQLite file), L0007 (a request from another site is refused), L0012 (forms
  checked in a real browser), L0014 (every example a form shows is accepted), L0026 (narrow
  lists are cards), L0035 (Back after a refusal), L0042 (nothing under the buttons), and L0008
  (money is whole cents, every input bounded).
- **Events:** each was met by a defect or the person's answer in the product it was born in
  (the pet shop for six, the library for L0035 and L0042). Runs 006, 012 and 013 each offered
  the labels with the lessons they bring, and the person accepted them. L0026's cases refused
  the first build of the library and of the tracker. L0042 was met as a defect by three
  products apart.
- **Products that met it:** 4 for L0006, L0007, L0012, L0014 and L0026; 3 for L0035 and L0042;
  2 for L0008, the two that take money.
- **A yes changes:** nothing in force: all eight already hold for every product that chooses
  their label, and their cases pass on all four builds (below). It would be the first ruling as
  common on record, for lessons the person has accepted only from one-line summaries, and for
  L0042 not at all. The steward may want L0042 and L0035 apart from the six older ones.

### Card 7 — a sale is voided whole
- **The sentence:** A sale is recorded with the amount the server computed and is never edited:
  it is voided whole, once, and stays on record.
- **Events:** L0010, the person's answers 8 and 9 in run 001; L1204, answers 8 and 10 of run
  012, asked with the pet shop's answer recommended.
- **Products that met it:** 2, the only two that sell. Both also say that prices include tax
  (L0025, L1208), which is not in the sentence.
- **A yes changes:** it would go under `money` beside L0008, for the next product that takes
  money, and one question fewer there. Two products is the least evidence of the seven. Not one
  of the four families the instruction named.

### Candidates with no card in this queue
- **The server sets every date** (L0029, L1206, L1305: three products). Kept as precedent and
  shown to a new product. No card, because seven was the most asked for and this has the
  weakest record: in each of the three the sentence is the builder's wording of an answer about
  loan periods, the day's totals or due dates. It was not one of the pet shop's answers.
- **Six `always` lessons** that two or more products met: L0001, L0013, L0019, L0023, L0024,
  L0037. They are about how the work is done; the cards above are about what products decide.

## Precedent: what a new product's session is told

Seven files in `precedent/`. The four families the instruction named are in the records of runs
006, 012 and 013, each of which says "four were the earlier products' questions asked again":
one click or a question page, correcting and removing, what the pages show, the bounds. Three
more were found by this run reading the 34 lessons side by side: who uses it, a sale is voided
whole, the server sets every date. Those three are one session's reading and nobody else has
checked them.

A new product's session reads, for each: the question, how many products answered and which,
and the answer in one sentence. The products are counted from the lessons, not written: a fifth
product that answers "corrected, never removed" makes it "5 products" by writing its own
lesson. No lesson number is shown, so that the session is not sent to read another business's
rules.

"What it is built on" is asked of every product too. It is not a file in `precedent/`, because
its answer is a choice of labels and the labels are in front of the session with their
lessons; the handoff says that all four products chose three of them.

## Measures of runs 001 to 013

From `./check --measures`, with `-` where the record does not say:

| Run | Questions | As precedent | Defects by looking | Minutes | Tokens |
|---|---|---|---|---|---|
| 001 pet shop | 14 | 0 | 2 | 13 | - |
| 002 pet shop, rebuilt | 4 | 0 | 1 | 10 | - |
| 003 variants by behaviour | 0 | 0 | - | 15 | - |
| 004 rebuilt, no history | 3 | 0 | 1 | 16 | - |
| 005 labels | 0 | 0 | - | - | - |
| 006 school library | 14 | 4 | 2 | 55 | - |
| 007 library review | 0 | 0 | 0 | 30 | - |
| 008 growth | 0 | 0 | 0 | 50 | - |
| 009 loading | 0 | 0 | - | 45 | - |
| 010 library rebuild | 0 | 0 | 1 | 20 | - |
| 011 parallel | 0 | 0 | 1 | - | - |
| 012 canteen till | 15 | 4 | 2 | - | - |
| 013 maintenance requests | 16 | 4 | 1 | 85 | - |

What the numbers are, where the records are not alike:

- **As precedent.** No run asked "four products answered this way; the same here?". Runs 006,
  012 and 013 each asked four questions again in full with the earlier answer as the
  recommendation; that is counted, and each line says so.
- **Defects by looking** are counted only where the record names them. Empty for 003, 005 and
  009, whose records name none and do not say there was none. 007 and 008 each found one defect
  by a case and none by looking.
- **Minutes** are as each record gives them, and the records do not agree on what they count:
  001 and 002 leave out the wait for the answer, 004 and 006 include it, 013 is two parts added.
  011 says "not timed"; 012 gives two commit times and no more; 005 gives nothing.
- **The three new products asked 14, 15 and 16 questions**, four of each already answered by an
  earlier product. A fifth that confirms seven as precedent and is not asked what card rulings
  settle should be clearly under 15; that is what the next run measures.

### Tokens: what a session here can know

It can know them. Claude Code (2.1.332 here) writes the session's transcript as a JSON Lines
file, `~/.claude/projects/<the directory>/<session id>.jsonl`, with the id in
`CLAUDE_CODE_SESSION_ID`. Every answer of the model is a line of type `assistant` whose
`message.usage` is what the API returned: `input_tokens`, `cache_creation_input_tokens`,
`cache_read_input_tokens`, `output_tokens`. One answer is written once for each part of it,
under one `message.id`, so adding every line counts an answer several times; `./check --tokens`
keeps the last line of each id.

What it does not know, said plainly:

- **Runs 001 to 013: nothing.** No record states tokens, and each session's transcript was in a
  container that is gone. Those places are empty and stay empty. What would have had to supply
  the number: the session itself reading its transcript before its last commit, as this run
  does, or the service that ran it.
- The turn that writes the number and commits it is not in the number.
- Whether a sub-agent's use is in the same file was not seen: this run used none.
- Whether the last line of an answer always carries its final `output_tokens` was not
  verified against anything outside the transcript. It is what the transcript holds, not a bill.
- It is a command a session must remember to run (the handoff tells it to). A hook at the end
  of a session could write it without being asked; none does.

## Lessons: 4 added, all with a case, case first

| | With a case |
|---|---|
| From the coordinating session's instruction | L1401 a product's lessons are its own, L1402 every lesson has a state, L1403 precedent is shown and not in force, L1404 a run states its measures |

Changed on that instruction: L0041's file (what the text holds with no product) and its case.

- `e1d5003` L1401 to L1404, their four cases, and this record begun. Each case failing: "34
  lessons that are one product's own are shown"; "has the state None"; "no question in
  precedent/"; "has no section `## Measures`".
- `2eb069a` the check, the 60 states, the seven questions, the measures of thirteen records.
  The four pass. Two older cases failed on the first whole check, each because the small tree
  it plants had lessons with no state and records with no measures: `cases/1101` and
  `cases/1102`. What they plant was given both; what they measure is as it was.
  `./check --selftest` has two more wrong trees.
- **A defect in this run's own case, found by a try.** The first `./bring --try` of the school
  library failed on `cases/1404` and on nothing else: the case took any three digits in what
  `./check --tokens` prints for a missing transcript as a number of tokens, and the path of
  its scratch folder, which is named there, sometimes holds three digits. It had passed five
  times before. The case now looks for a measure's line. No lesson: L0001 and L0002 already
  say what a case must do, and this was a wrong test of a right answer.

What the four cases measure, each by its last line:

- L1401: with no product the hook prints 9 lessons of practice, none of the 34 that are one
  product's own, and 4 products each with its count, in 4,656 characters in a copy with no
  branch; a fifth product with nine lessons adds 29; 3 of 3 wrong variants refused.
- L1402: 64 lesson files, local 25, candidate 39, common 0, retired 0, as the check prints; 4
  right states accepted in a planted tree, 9 of 9 wrong ones refused.
- L1403: 7 questions put to a new product's session, each with its answer and its products; a
  fifth product that answers one is counted; a product of practice alone runs none of the cases
  of the 25 lessons that answer them; 3 wrong hooks and 2 wrong trees refused.
- L1404: 14 records each state the eight measures; 3 right records accepted, 6 of 6 wrong ones
  refused; a planted transcript of 2 answers, one written twice, adds up right.

## Check at the end

    lessons 64 · in force 21 · not in force 43 · with a case 55 · prose only 9 · cases run 16 · cases not run 42 · product: none · product 0 lines · cases in force 1714 lines · at the start of a session CLAUDE.md 9214 bytes and 4856 characters from the hook (4856 with no product) · 28 s

`./check --selftest`: accepted 8 of 8 right trees, refused 37 of 37 wrong.

## The four products against this tree (`./bring --try`)

Each ran this tree's whole check with that branch's product in a scratch copy and kept nothing.
The pet shop was tried on `2f1f6b7` and the other three on `5a1f32c`, which differs from it by
two lines of `prompts/README.md`; the final tree differs from that by this record alone.

| Branch | Product | Result | In force | Cases run | Time |
|---|---|---|---|---|---|
| `run/005-labels` | pet shop | meets what is here | 39 lessons | 36 | 87 s |
| `run/010-library-rebuild` | school library | meets what is here | 37 | 34 | 111 s |
| `run/012-canteen-pos` | school canteen | meets what is here | 38 | 35 | 93 s |
| `run/013-maintenance-requests` | maintenance requests | meets what is here | 38 | 35 | 108 s |

A first round on `2eb069a` was stopped after two: the pet shop met it, and the library failed on
`cases/1404` alone, for the defect in that case told above.

No product's branch was touched. With a product in the tree nothing this run added is in force
for it but the four `always` lessons, whose cases plant their own trees.

## Decided by the session and not asked, for the person to overrule

1. **A product is told from practice by its file under `surface/`**, the sign that was there.
   A list of products in one file was considered and not made: every new product would write
   in it, and two runs at once would be refused at the base for it (L1102).
2. **A lesson with a product's label and a label of practice is practice.** None exists.
3. **The products' own lines stay in `LESSONS.md`.** They are left out of the text at the
   start and nowhere else; a session that opens the file sees them.
4. **What an event is**, and that a case passing on a first build is not one.
5. **A label chosen by the person for a product counts as that product's answer** for each
   lesson then under it. Without this, six of the eight candidates of practice are local.
6. **`always` lessons have states by the same rule**, with "the scaffold" as who met it where
   no product did.
7. **An acceptance recorded before the states existed is not a ruling as common.** So none is
   common. Read the other way, the lessons the person decided or accepted, by their Source,
   and whose case has run on every product they apply to would be common: L0006, L0007,
   L0008, L0012, L0014, L0026 and L0035 of practice, and among the `always` ones L0019, L0023,
   L0024 and L0034.
8. **The state changes nothing that is in force.** A local lesson of practice still holds for
   every product that chooses its label.
9. **Precedent is only of products' own lessons**, needs two products, is counted and not
   written, is shown only while there is no product, and shows no lesson number.
10. **Three questions beyond the four named** were made precedent: who uses it, a sale is
    voided whole, the server sets every date.
11. **Which seven got a card**, and that the dates did not.
12. **The four token lines** in place of one number, because a sum of cached and uncached
    tokens means nothing; and that 006, 012 and 013's repeated questions count as precedent.
13. **Minutes are copied as each record gives them**, though they do not count the same thing.
14. **The case of L0041 was changed**, and what `cases/1101` and `cases/1102` plant.
15. **Nothing in `bring` was changed.** A file in `precedent/` is brought whole like any file;
    two runs that both reword one question will be refused at the base, as for any shared file.
16. **`CLAUDE.md` grew by 2,071 bytes.** The four lessons are `always` because they are about
    how the work is done.

## Not verified

- **The person has seen none of it**: not the lessons, the states, the questions or the cards.
- **No real session was started on this tree.** The cases run the hook's command as a session
  start does and read what it prints. That a new session is given the 4,856 characters, and
  what it does with seven questions asked before, is the next run's to show.
- **The states are one session's reading of the record.** Each has its events written under
  it so that a reader can dispute it; nobody has.
- **The sentences on the cards and in `precedent/` are this run's words** for what four
  products' lessons say. A lesson was read by its line and its Source, not by its case.
- **Whether fewer questions follow.** Nothing here was tried with a fifth product.
- **Tokens**: as said above, the transcript and not a bill.
- **`bring` with a branch made before this run.** A run begun from the old base and brought
  here would arrive with lessons that have no state and a record with no measures, and the
  check after the bring would say so. No run is out; the four product branches are tried, not
  brought.
