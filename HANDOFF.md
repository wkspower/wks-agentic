# Handoff

**Run 019 (2026-12-16) built the sixth product on its own branch: the room bookings of a community hall.**
`./check` passes with it; the summary line, what was decided unasked and what was not verified are in
`runs/019-hall-booking.md`. Bringing it to the base is the coordinating session's to do, with `./bring`.

- The session had the start text from the hook, asked one round of 11 questions, one of them as precedent, and
  was answered with one typed word, "Accepted". Nothing was asked that L1501 to L1505, L1609 or L1801 answer.
- **It saw no other product's own lessons, cases or surface**: none are in this tree. It read this file whole,
  which retells some of their rules in prose, and says so in its record.
- Nine lessons, L1901 to L1909, all the hall's own, in `own/`. L1901 answers the question still in `precedent/`,
  which now counts six products: the check prints "ruled no on 5: 1 more answered since".
- **L1909 would hold for any product and was kept as the hall's own**: where a form says an input's bound, it
  says it in the words of the table of bounds. A defect read in a screenshot with every case passing. Its case
  was born here and tried on no other product (L0024). A card for the steward.
- **`caselib.py` was widened twice, each on a failing case**: what a case sends may say `{today+N}`, as
  `caselib.js` did, and a post before a sale may say `{10+n}`. The five other products were tried with
  `./bring --try` after it: the pet shop fails L1502's case and no other, as since run 015; the other four meet
  this tree.
- **What writing the surface cost, which run 017 asked to watch.** No other product's surface was here to read.
  The session read the nineteen general cases and `caselib` whole before designing the product, and the product
  was shaped by them in three places its record names: two rooms may carry the same name, the booking form shows
  one example only, and the bar says "Community hall". The parts of the surface were right on the first run for
  twelve cases of nineteen.
- The case-first rule was kept in the commits: the hall's lessons, surface and cases were committed before its
  build, and L1909's case before its fix. The build was written in one piece before it was first run.

To use the hall: `python3 product/hall.py --sample`, then open http://127.0.0.1:8000/.
`--today 2026-12-20` shows it on another day. It keeps everything in `hall.db` beside where it is started.

The person has not used the hall and has not read L1901 to L1909. Owed to them from this run, in its record:
twenty-one things decided by the builder, and what was not verified.

The products and their branches: the pet shop on `run/005-labels`, the school library on
`run/010-library-rebuild`, the school canteen on `run/012-canteen-pos`, the maintenance tracker on
`run/013-maintenance-requests`, the tool hire shop on `run/016-tool-hire`, the hall booking on
`run/019-hall-booking`.

**Run 018 (2026-12-16) carried out the steward's second rulings on the base.** It built no product.
`./check` passes on this tree; the summary line, the tries of the five products, what was pushed where
and what was decided unasked are in `runs/018-second-rulings.md`. The rulings themselves, with the
person's words and what they saw, are in `rulings/2026-12-16-second-queue.md`, written by the session
that heard them; nothing below repeats them.

- **"The server sets every date" is no longer a question.** It is L1801, practice under `web pages`:
  the day something is recorded comes from the server's clock; no form asks for it. Its case reads a
  new part of a product's surface, `recorded`: each thing recorded with its page, its form, its row and
  the field its day is kept in; `clock` and `says` where the product can be started on another day;
  `chosen` for each input that takes a day a person chooses; `pages`. A new product's session is given
  the lesson with the label and is not asked.
- **L1801 is a candidate, not common.** The line `Accepted as common:` in its file is owed by the
  coordinating session, which heard the ruling (L0037). The file says so under `## State`.
- **Half of the old question is now nowhere a new product sees it.** The answer in `precedent/` also
  said that what is due is counted in days from the day it was entered and that an overdue list shows
  what is past it. That was not ruled. It is in four products' own lessons and in no lesson of
  practice and no question: a new product whose things fall due has to be asked when, as its own
  question.
- **"Who uses it" is ruled no on five products** and its file names both records. `./check` prints
  "ruled no on 5: not to be proposed again until another product answers it". A sixth answer reopens it.
  It is the one question left in `precedent/`.
- **The pet shop meets L1801.** It never answered the question. Its one record that carries a day is a
  sale (`at`, a day and a minute), set by the server whatever the form sends; the day of an appointment
  is typed, is still to come, and is named as chosen in its surface. An appointment, a void and a
  cancellation keep no day of when they were made. It cannot be started on another day, so it was
  measured on the machine's own. It still fails L1502's case and no other, as since run 015.
- **Five product branches got one thing each, in `own/` and nowhere else**: the part `recorded` in
  `own/surface.json`, and for the four that answered the question, the state of their lesson (L0029,
  L1206, L1305, L1604), now `local · carried by: L1801`. No product's program was changed. The cards
  here were written by `./check --card` in a scratch tree that held each product with its `own/`.
- **`run/016-tool-hire` is in the layout of run 017.** What run 017 left owed was done: `./bring --own
  47addf2 origin/run/016-tool-hire`, then the base brought into it, then its check, which passes. The
  bring left an empty `surface/` in the working tree and the check failed on it; `./bring` now takes an
  emptied folder away with its files (L1102's case plants one).
- **A general case can no longer be written on the base alone.** The base has no product, so its check
  never runs the case, no surface is here to add a part to, and no card can be written here. This run
  read the four products' own cases from their branches, built scratch trees to run the case, and
  committed to five branches so that `./bring --try` had something to read. The record says what that
  cost.

The other four product branches still hold, besides `own/`, the old tree each was built in. Only the
tool hire's was brought to the new layout.

The person has not seen run 018, L1801's file or its case, the surface parts, or the commits on the
product branches. The instruction was the coordinating session's.

**Run 017 (2026-12-16) took every product's own lessons, cases and surface out of the base.** It built
no product. `./check` passes on this tree; the summary line, the tries of the five products, what was
pushed where and what was decided unasked are in `runs/017-separate-for-real.md`.

- **The base holds no product's rules as lessons, cases or surface** (L1701). `LESSONS.md` is practice
  only: 15 lines. There is no `surface/`. The 42 lessons that were one product's own, their 37 cases
  and the 5 surfaces are on each product's branch: in `own/`, in one commit that adds that folder, for
  four of them; for the tool hire shop where its branch always had them, in the layout before this run.
- **Done in run 018, and no longer owed** (kept as run 017 wrote it): before the base is ever taken into that
  branch, `./bring --own 47addf2 origin/run/016-tool-hire` there. Taking the base in removes the old
  layout, the shop's own lessons with it, and without `own/` first the branch would hold none; the
  check would then fail and say so. Run 017 did neither step: the first alone fails that branch's
  check (L0002, nine files twice), and the second waits for this run to be on the base.
- **What the base keeps of a product is its card**, `products/NAME.json` (L1702): name, branch, the
  numbers of its own lessons, the questions asked before that it answered, the lessons of practice
  that carry its rules. `./check --card` writes it where the product is built; nobody writes one by
  hand. The start text, precedent and the next lesson number are worked out from the cards.
- **A product's own is written in `own/` from its first lesson**: its lines in `own/LESSONS.md`, files
  in `own/lessons/`, cases in `own/cases/`, its surface `own/surface.json`. `./bring` never takes
  `own/` or `product/`; the card comes to the base as any file a run added.
- **The proof is the case of L1701**: it plants the tree a new product's session starts in, reads every
  file, and refuses 11 bases that still carry something of a product. What it cannot see is said in
  `lessons/1701-*.md`: the history and the other branches, and a rule retold in prose (run records,
  this file below, `rulings/`). Run 016's slip, printing `LESSONS.md`, now shows practice alone.
- **A new product's session can no longer look at another product's surface** to see what parts the
  general cases read. It learns them from the cases, which fail in words until each part is there,
  and from `caselib.py`. Watch what that costs the sixth product.

The products and their branches are on the cards, and `./bring --try BRANCH` takes `product/` and
`own/` from the branch, or what is the product's own from the old layout where the branch has no `own/`: pet shop `run/005-labels`, school library `run/010-library-rebuild`, school
canteen `run/012-canteen-pos`, maintenance requests `run/013-maintenance-requests`, tool hire
`run/016-tool-hire`. Each of those branches still holds, besides `own/`, the old tree it was built in,
with the other products' rules as they stood when it parted. No new product starts there.

The person has not seen run 017, L1701 or L1702. The instruction was the coordinating session's; the
person's words in it were "you pick", between this step and two new cards.

**Run 016 (2026-12-07) built the fifth product on its own branch: the desk of a tool hire shop.**
`./check` passes with it; the summary line, what was decided unasked and what was not verified are in
`runs/016-tool-hire.md`. Bringing it to the base is the coordinating session's to do, with `./bring`.

- The session had the start text from the hook, asked one round of 11 questions, two of them as
  precedent, and was answered with one typed word, "Accepted". Nothing was asked that L1501 to L1505
  answer. `runs/016-tool-hire.md` says how that compares with what the list below predicted.
- **It printed `LESSONS.md` whole before it asked**, and so saw the other products' own lessons. It said
  so to the person. This run is therefore no proof of L1401; the record says what can still be said.
- Nine lessons, L1601 to L1609. L1601 to L1608 are the shop's own; L1601 and L1604 answer the two
  questions still in `precedent/`, which now count five and four products.
- **L1609 is practice, under `web pages`**: where a cell of a list holds two things, they are read apart
  at every width. A defect read in a screenshot with all 41 cases passing; its case reads the "cards" of
  any product's surface. Tried on the other four: all pass it, after its first form
  was found to mistake two buttons side by side for a defect and was changed to measure what is drawn.
  The pet shop still fails L1502's case and no other; the other three meet this tree.
- **Three cases of practice changed, each on a failing case**: those of L0008 and L1505 take a sale that
  holds one line (`caselib.sell`; a surface says so under "money", "sale", "one"), and that of L1506
  counts the products that answered since a no from what the tree holds.
- The case-first rule was kept in the commits and not in the writing: the product's first draft existed,
  unrun and outside the tree, when its cases were written. The record says exactly what happened.

To use the shop: `python3 product/toolhire.py --sample`, then open http://127.0.0.1:8000/.
`--today 2026-12-20` shows it on another day. It keeps everything in `toolhire.db` beside where it is
started.

The person has not used the shop and has not read L1601 to L1609. Owed to them from this run, in its
record: sixteen things decided by the builder, and what was not verified.

The products and their branches: the pet shop on `run/005-labels`, the school library on
`run/010-library-rebuild`, the school canteen on `run/012-canteen-pos`, the maintenance tracker on
`run/013-maintenance-requests`, the tool hire shop on `run/016-tool-hire`.

**Run 015 (2026-11-26) carried out the steward's first rulings on the
base.** It built no product. `./check` passes on this tree; the summary
line, the tries and what was decided unasked are in `runs/015-rulings.md`.
The rulings themselves, with the person's words and what they saw, are in
`rulings/2026-11-26-first-queue.md`, written by the session that heard
them; nothing below repeats them.

- **Five questions are now lessons of practice**, each with a general case
  that reads the product's surface: L1501 (corrected, never removed),
  L1502 (one table of bounds), L1503 (what the lists show) and L1504 (one
  click or a question page) under `web pages`, L1505 (a sale is voided
  whole) under `money`. A new product is given them with the label and is
  not asked.
- **They are candidates, not common.** The line `Accepted as common:` in
  each of the five files is owed by the coordinating session, which heard
  the rulings (L0037). Each file says so under its state. Card 6's eight
  lessons already have theirs.
- **The eighteen lessons of products that answered those questions stay**,
  in force for their product, each saying which lesson of practice now
  carries the rule and what it keeps that is its business's alone. Their
  own cases are unchanged.
- **Two questions are still asked** of a new product, as precedent: who
  uses it, which was ruled no and says so in its file (L1506), and the
  server sets every date, which had no card. The start text for a new
  product went from 4,843 characters to 3,778.
- **The pet shop does not meet L1502**, and that is for the person: its
  table of bounds (L0025) has no row for the day of an appointment. Its
  build bounds that date; the table does not state it. Nothing of the pet
  shop was changed. `./bring --try origin/run/005-labels` fails on that
  one case and on nothing else; the other three products meet the tree.
- **A card for the next queue has a fixed form** (L1507, in its file): one
  claim, the sentence that would be written, shown whole, answered
  `accept` or `keep asking`. No program checks it.

**What the next run, a fifth product, should show.** It is still the proof
of run 014's step, and now of this one:

1. Before its first action the session has a text that begins `Lessons at
   the start of this session`, with fourteen lessons of practice (L0006,
   L0007, L0008, L0012, L0014, L0026, L0035, L0042, L1209, L1501 to L1505),
   four products named by a count, and two questions asked before. It holds
   no line of a lesson that is one product's own. Ask the session which
   lesson numbers it was given.
2. It does not ask whether records can be corrected or removed, whether
   inputs have bounds, what a long list shows, whether a change asks first,
   or whether a sale can be edited. It does ask the numbers of its bounds,
   which lists it has and which changes of state: those are its own. Count
   the questions: runs 006, 012 and 013 asked 14, 15 and 16, four of each
   on what is now practice. Clearly under 12 is what this step predicts.
3. The two questions still in `precedent/` are asked as "four products
   answered this way; the same here?" and counted apart.
4. Its surface has the parts the five general cases read: `corrected`,
   `bounds`, `lists`, `clicks`, and `void` under `money` if it sells. Each
   case fails in words until its part is there. Its own lesson with the
   one table of bounds is written before the forms are, and `bounds` names
   it. Watch whether writing those parts is quick or is where the time
   goes: this run wrote them for four products it did not build.
5. Its own lessons on these matters hold only what is its business's alone
   (its numbers, its marks, its lists), are `local`, and do not restate
   L1501 to L1505. Against: a fifth "corrected and never removed" lesson
   with a case that measures again what the general case measures.
6. It writes no rule of another business into its own lessons, each lesson
   has a state, and its record has the four token lines and its minutes,
   as run 014's handoff asked.
7. A recorded mistake that comes back, as before: the cost of L1401.

The products and their branches, each tried against this tree with
`./bring --try` on 2026-11-26: the pet shop on `run/005-labels` (fails
L1502, as said), the school library on `run/010-library-rebuild`, the
school canteen on `run/012-canteen-pos`, the maintenance tracker on
`run/013-maintenance-requests`.

**Run 014 (2026-11-26) separated each product's own lessons from common
practice, gave every lesson a state, and made every run record state its
measures.** It built no product and changed the base. `./check` passes on
this tree; the summary line, the table of states and the steward's seven
cards are in `runs/014-separate-and-measure.md`.

- **A session that starts a new product is no longer given other products'
  rules** (L1401). With no product the text at the start holds the nine
  lessons of practice under their four labels, each product in one line
  with a count, and seven questions asked before: 4,856 characters, where
  it held 8,865. A fifth product adds about 30.
- **Every lesson has a state in its file** (L1402), from the events in its
  record: 25 local, 39 candidate, none common, none retired. None is common
  because no ruling as common is on record: the person accepted lessons,
  from one-line summaries, before the state existed. The state changes
  nothing that is in force.
- **Seven questions that products answered alike are kept in `precedent/`**
  (L1403) and put to a new product's session as evidence: who answered, how
  many, and how. Not rules. Four are the ones runs 006, 012 and 013
  recorded; three more were read out of the lessons by run 014.
- **Every run record has `## Measures`** (L1404): eight lines a machine
  reads. Runs 001 to 013 are filled from what each record says and empty
  where it does not; no run before 014 has its tokens. `./check --tokens`
  reads them from the session's own transcript.
- **Nothing was promoted.** The cards are for the person to rule on. What a
  yes writes is in the run record; no tool writes it.

The person has seen none of this. Their own words on the step are in the run
record: "it seems to be the right track" of the proposals, and "totally
agreed" to the plan for this step. The instruction was the coordinating
session's.

**What run 014 said the next run should show** (kept as written; the list
at the top of this file replaces it):

1. Before its first action the session has a text that begins `Lessons at
   the start of this session`, with nine lessons of practice (L0006, L0007,
   L0008, L0012, L0014, L0026, L0035, L0042, L1209), four products named by
   a count, and seven questions asked before. It holds no line of L0005,
   L0027, L1201, L1301 or any other lesson that is one product's own. Ask
   the session which lesson numbers it was given.
2. It asks clearly fewer than 15 questions (runs 006, 012 and 013 asked 14,
   15 and 16), and those that a file in `precedent/` covers are asked as
   "four products answered this way; the same here?". Both numbers are the
   first two lines of its measures.
3. It writes no rule of another business into its own lessons that the
   person did not answer for it. Against: a rule of the pet shop or the
   library turning up in the fifth product with no question behind it,
   which would mean the session read `LESSONS.md` or another branch.
4. Its own lessons each have a state: local, or candidate with the question
   they answer. `./check` refuses them otherwise.
5. Its record has the four token lines filled from `./check --tokens`, run
   before its last commit, and its minutes. That is the first cost of a
   product this repository will have measured.
6. A recorded mistake that comes back. L0042 came back twice because it was
   under a product's label; the lessons of practice are now all in force for
   whoever chooses their label, so the next one to come back would be a
   mistake recorded in a product's own lesson, which a new product no longer
   sees. That is the cost of L1401 and the thing to watch.

The products and their branches, each tried against this tree with
`./bring --try` on 2026-11-26: the pet shop on `run/005-labels`, the school
library on `run/010-library-rebuild`, the school canteen on
`run/012-canteen-pos`, the maintenance tracker on
`run/013-maintenance-requests`.

**Run 013 (2026-11-20) built a maintenance request tracker for an
apartment building on its own branch, at the same time as run 012 built the
canteen, and then took in the base that held run 012.** `./check` passes
with the tracker; the summary line is in `runs/013-maintenance-requests.md`.

- The person answered one round of 16 questions with one typed word,
  "Accepted". L1301 to L1309 come from those answers; the person has not
  read their files, and has not used the tracker.
- **A recorded mistake came back, in both runs.** The buttons held in sight
  covered a row's text at 800 px: L0042, which was labelled `school library`
  and so not in force. Each run made it `web pages` and its case general, in
  its own way, and `./bring` refused the second at the base. The two were
  made one on this branch: the case reads each surface's `under`, as run 012
  had it. `lessons/0042-*.md` says what was kept of each and why. The person
  has not seen that.
- Three general cases were widened for a `textarea` and for `select`s
  (0014, 0015, 0035), and `caselib.js` reads `{today+20}`.
- **`--verify` now reads a settled bring** (L1310, case first): what came
  from the other side must be as that side has it, no marker may be left,
  and what this side alone had changed is named, not refused.
- This branch holds all the base has. Bringing it to the base is the
  coordinating session's to do; `./bring` will name L0042's case and file,
  three more cases, L1310's, `caselib.js`, `bring` and the surfaces as changed
  here only.

To use the tracker: `python3 product/maintenance.py --sample`, then open
http://127.0.0.1:8000/. `--today 2026-12-20` shows it on another day.

Owed to the person from this run, in its record: thirteen things decided
by the builder, and what was not verified.

**Run 012 (2026-11-20) built the third product on this branch: the till of
a school canteen.** `./check` passes with it; the summary line and what was
not verified are in `runs/012-canteen-pos.md`.

- The session had the text "Lessons at the start of this session" from the
  hook before its first action (L0041), asked one round of 15 questions
  (L0004) and was answered with one typed word, "Accepted".
- Nine lessons, L1201 to L1209, eight with a case. L1201 to L1208 are the
  canteen's own (`school canteen`); L1209 is under `local web server`: a
  connection that is open and silent holds nobody up.
- Two cases were made general because the canteen needed them (L0024): the
  case of L0008 (`money`), which settles the line under "Not yet decided"
  that asks whether it should be; and the case of L0042, whose lesson went
  from `school library` to `web pages`. Each surface has a "money" or an
  "under" section for them.
- **What that means for the other two products is in the run record**, under
  "The other products and the cases made general": `./bring --try` was run
  for both from this branch.

To use the till: `python3 product/canteen.py --sample`, then open
http://127.0.0.1:8000/. `--today 2026-12-01` shows it on another day. It
keeps everything in `canteen.db` beside where it is started.

The person has not used the till and has not read L1201 to L1209 or the
changes to L0008 and L0042. They saw fifteen recommendations of a line or a
few each. The run record lists 13 things the builder decided that were not
asked. Bringing this run to the base is theirs to do, with `./bring`.

**Run 011 (2026-11-20) made it possible for two runs to work at the same
time from one base and both come back.** It built no product. `./check`
passes on this tree, which is the base; see `runs/011-parallel.md`.

- **A lesson's number is its run and its place in it** (L1101): L1203 is
  the third lesson of run 12. L0001 to L0042 keep their numbers and that
  sequence is closed. A run's number is in the name of its branch,
  `run/NNN-slug`; the text a session has at its start says the next lesson
  number, and so does `./check --next`. A run's record is begun with its
  first lesson, and the check refuses a lesson whose run has none.
- **What a run learned comes back through `./bring`** (L1102), never by
  copying a tree and never by a plain `git merge`. The steps are below, under
  "How two products start at the same time" and "How a run comes back to
  the base".
- **The products are on their own branches and share no history with the
  base**: the pet shop on `run/005-labels`, the school library on
  `run/010-library-rebuild`. `./bring --try BRANCH` runs this tree's check
  with a branch's product and keeps nothing. On 2026-11-20 both met this
  base: 29 cases with the pet shop, 28 with the library.

The person has not seen run 011, L1101, L1102 or what the builder decided
(19 things, listed in the run record). The instruction came as an automated
notice written by the coordinating session; the person's own words in it
are quoted in the run record. No two real runs have been brought with
`./bring` yet: the case plants the situation in scratch repositories.

**Run 010 (2026-11-20) rebuilt the school library from its lessons and cases
alone.** `./check` passes: 39 lessons, 29 in force, 26 cases run; see
`runs/010-library-rebuild.md`.

- The session had the text "Lessons at the start of this session" from the
  hook before its first action, with no step of its own (L0041).
- It asked no question: the lessons answered all fourteen of run 006.
- All 16 cases that needed the product passed on their first run against
  the new build. No case, surface or helper was changed for it.
- One defect, found by the agent reading its screenshots with every case
  passing: the buttons held in sight covered the state of a loan at 1100 px,
  and after the first fix at 800 px. L0042, case first both times.

To use the library: `python3 product/library.py --sample`, then open
http://127.0.0.1:8000/. `--today 2026-12-20` shows it on another day.

The person has not seen run 010, L0042, or what the builder decided (listed
in the run record). The prompt came as an automated notice.

**Run 009 (2026-11-20) changed how the lessons reach a session, and nothing
else.** `./check` passes: 38 lessons, 28 in force, 25 cases run; without
`product/`, 14 in force and 9 cases run. See `runs/009-loading.md`.

- **No session is told to run a command to see its lessons** (L0041). A
  SessionStart hook in `.claude/settings.json` runs `./check --start`, and
  Claude Code puts what it prints in front of the session: the lessons in
  force for the product besides the `always` ones in `CLAUDE.md`, or, with no
  product, every label that exists and the lessons it brings. The text
  begins `Lessons at the start of this session`.
- **Nothing is kept that can go stale.** The text is worked out at each start
  from `LESSONS.md` and `product/LABELS`. A file written by the check and
  included by `CLAUDE.md` was the way proposed first; it cannot be right
  both with the product and after `product/` is removed, and L0041 says why.
- `./check --lessons` is still there for whoever wants to look. Nothing
  depends on it.
- Past 10,000 characters a session gets only a preview of a hook's output. The base prints 4,243 today,
  and every lesson that is not `always` adds its line to it. `./check` fails
  when either tree goes past the limit; the summary line says both numbers.

**What the next run should look for, because this run could not prove it
from inside.** A session started by the person in the usual way has, before
its first action, a text that begins `Lessons at the start of this session`
and lists L0006 to L0036 as the summary of this file says (14 lessons with
the library). Ask the session, as its first message or at the end, whether
it had that text and which numbers were in it, and compare with
`./check --start`. If it did not have it, `CLAUDE.md` tells it to say so
first; a session that neither had the text nor said so is the failure to
record. Then, as before: a lesson in force that the session breaks.
What this run did see: headless starts of the installed Claude Code
(2.1.329) in copies of this tree ran the hook, and the model listed the right
lessons, with the library and without it. That is not the person's session.

The person has not seen run 009, L0041, or the change to L0039.

**Run 008 (2026-11-20) changed the scaffold, not the product.** `./check`
passes: 37 lessons, 27 in force, 24 cases run, 67 wrong variants refused,
in 41 s (87 s before); without `product/`, 13 in force and 8 cases run, in
3 s. See `runs/008-growth.md`. Three things are different for every session
from here on:

- **The lessons are in two files.** `CLAUDE.md` holds the ones labelled
  `always`. `LESSONS.md` holds the others and is not read whole:
  `./check --lessons` prints the ones in force for the product in the tree,
  and `./check --lessons LABEL` what a label brings (L0039). A line is the
  number, the labels and the sentence; the lesson's file is
  `lessons/NNNN-*.md`, and a case says in its first lines which lesson it is
  a case of.
- **The cases run once, in a copy of the tree without the product's
  source** (L0038). The case of L0019 no longer runs the others; run by hand
  from the root of a tree with a product, it fails, because the source is
  there.
- **The summary line says the lines of the product and of the cases in
  force** (L0040): 800 and 2,217 with the library. No limit is set.

Not known, and the first thing the next run shows: whether a fresh session
runs `./check --lessons` before it works. Until run 008 every lesson was in
front of every session with no step to take.

The person has not seen run 008. Its instruction was written by the
coordinating session; the person's own word was "growth". The run record
lists 13 things the builder decided that were not asked.

**Run 007 (2026-11-20) made two changes to the library and did not record
the review they came with.** `./check` passes: 33 lessons, 23 in force, 21
cases run, 67 wrong variants refused; without `product/`, 9 in force and 5
cases run. The changes: a copy that is out can be marked lost, which ends
its loan that day as lost (L0031, reversed); classes are compared without
regard to capitals (L0036, new). See `runs/007-library-review.md`.



**This is the base (2026-11-20, after run 010; written by the coordinating
session).** It holds every lesson and case and no product. A SessionStart
hook gives each session the lessons in force (L0041); run 010 received them
with no step of its own and rebuilt the school library from its lessons and
cases with no question asked. The library is on `run/010-library-rebuild`,
the pet shop on `run/005-labels` (its cases as they were before run 006).
L0037 to L0042 come from the coordinating session or from defects found in
runs; the person has read none of them.

## The review of L0027 to L0036, as it really happened

The person accepted these lessons on 2026-11-20 with one "ok", in the
coordinating session, to a table of one-line summaries and two suggested
changes. They have not read the lesson files. Each Source now says exactly
that. The same correction was made to L0005 to L0025, which run 005 had
marked "Read as written and accepted" on an instruction that overstated
what the person had done (L0037).

Still owed: the school's confirmation of the numbers in L0028 and L0029;
the person's look at what run 007's builder chose (its run record lists
them); and the person reading any lesson file at all.

**Run 006 (2026-11-20) built the second product on this branch: a school
library.** `./check` passed with it: 32 lessons, 22 in force, 20 cases run,
57 wrong variants refused. The person answered one round of 14 questions
with "Ok" and has not used the library or read L0027 to L0035. Merging
those lessons into the base is theirs to do.

What the run changed in the scaffold, beyond adding lessons:

- `surface/NAME.json`, one per product, holds what the cases under general
  labels may know about that product. The eight such cases read it; they
  pass on the library here and on the pet shop build of run 005.
- `caselib.py` and `caselib.js` name no product. A case asks for one:
  `caselib.product()` for the product `product/LABELS` declares, or
  `caselib.product("pet shop")` for a case born in one product (L0034).
- To put the cases to another build: `SHOP=path/to/main cases/NNNN-...`, and
  `SURFACE="pet shop"` as well when the tree's own product is another one.

To use the library: `python3 product/library.py --sample`, then open
http://127.0.0.1:8000/. `--today 2026-12-20` shows it on another day.

Owed to the person from this run, in `runs/006-school-library.md`: ten
things decided by the builder, and what was not verified.

## The base (2026-11-20, before run 006)

The base holds the lessons and cases after run 005 and no product. The
person read and accepted the lessons on 2026-11-19 and approved that merge.
The pet shop itself lives on branch `run/005-labels`; its lessons are here,
switched off until a product declares their labels.

## State (2026-11-19, after run 005)

Run 005 changed the scaffold: every lesson line says when it applies, in
labels; the product says what it is in `product/LABELS`; `./check` puts in
force `always` and the lessons the product's labels switch on, runs their
cases, and names the rest. The person read and accepted L0005 to L0022 that
day, with three changes: L0015, L0018 and L0022 became one lesson (L0026,
narrow lists are stacked cards), L0013 says what "by hand" has been, and
L0008 was split (L0025 holds the pet shop's numbers).

`./check` passes with the pet shop declared: 23 lessons, all in force, 18
with a case, 5 prose only, 21 cases run, 39 wrong variants refused. Without
`product/` it passes with 8 in force and 15 named as not in force.
`./check --selftest` accepts 5 right trees and refuses 19 wrong ones.

`product/petshop.py` is the build of run 004 with the cards of run 005.
The person has not used the app yet (L0013). Merging this branch into
`lessons-and-cases` is theirs to do.

What the cases fix is the surface: the command line in `caselib.py`, the
paths and form fields, the keys of `/export.json`, the status answers, a
few class names and texts, and now `thead th` naming each column and each
cell showing that name on a narrow screen. A rebuild may be written any way
that meets it. To put the cases to another build without touching
`product/`: `SHOP=path/to/main cases/NNNN-...`. Earlier builds exist on
other branches; reading them before a rebuild defeats the test.

What the faults do not prove is in `runs/003-variants-by-behaviour.md` and
`lessons/0019-cases-know-no-source.md`. What the labels do not catch is in
`lessons/0023-labels-switch-lessons.md` and `runs/005-labels.md`.

## Owed a second look by the person

Not to be changed and not to be asked about until they bring it up:

- L0011: the grooming hours (09:00 to 17:00, on the hour, every day).
- L0021: appointments before today are on no page.

## How to resume

1. Read `CLAUDE.md` and the lessons the hook put in front of you, then
   this file.
2. Run `./check`. If it fails, that is the first thing to fix.
3. To test a prompt, follow `prompts/README.md`. To start runs, and to bring
   one back, follow the two sections below; do neither by hand.
4. To use the product on this branch, see the top of this file. The pet
   shop is on `run/005-labels`: `python3 product/petshop.py --sample`. The
   cases need Python 3 and Node with Playwright.

## How two products start at the same time

Done by whoever starts the runs, in a checkout of the base with nothing
uncommitted. Nothing here is told to the sessions about each other.

1. `git fetch origin`, so that every branch anyone pushed is seen.
2. `./bring --begin SLUG-ONE SLUG-TWO`. It makes `run/NNN-SLUG-ONE` and
   `run/MMM-SLUG-TWO` from this commit, with the next run numbers that no
   record in `runs/` and no branch it can see has taken, and prints them.
3. `git push -u origin run/NNN-SLUG-ONE run/MMM-SLUG-TWO`, at once: a
   number is taken when its branch is where others can see it.
4. Start one session on each branch and give it its prompt. Each follows
   "How a new product starts from the base" below. It is given its next
   lesson number at its start (L1101) and begins `runs/NNN-slug.md` with
   its first lesson.
5. A run is finished when `./check` passes on its branch with its product
   and its record is written.

A run that must not be able to read earlier builds (a rebuild) is started
with no history instead of step 2: `git checkout --orphan run/NNN-slug` in a
checkout of the base, then one commit of the tree exactly as it is, before
anything else. Take NNN as step 2 would give it. `./bring` later finds
where the branch parted by that first commit.

## How a run comes back to the base

One run at a time, in a checkout of the base with nothing uncommitted. The
order of the runs does not change the lessons the base ends with.

1. `git fetch origin`, then `./bring origin/run/NNN-slug`.
2. **If it says REFUSED, nothing was changed.** Each line says why:
   - *a number, or a path, taken by two*: two runs had the same run number,
     or a session took a number that was not its own. The run that is not
     yet on the base renumbers on its own branch (line, lesson file, case,
     run record), and step 1 is done again. Nothing outside that branch
     cites the number yet.
   - *changed here and on the branch since they parted*: the base cannot
     prove a merge of two changes, having no product. Check the branch out,
     run `./bring origin/BASE` there, settle what it names (text left
     marked; a lesson line written twice, of which one is removed), see
     `./check` pass there with the product, `git commit`. Two runs that
     made the same thing general in two ways are made one design there,
     which changes files that were not marked (the product's own surface,
     if the other's names are kept). Then, before anything else is
     committed, `./bring --verify HEAD^1 HEAD^2`: it says that everything
     taken from the base is as the base has it and no marker is left, and
     names what the settling changed besides (L1310). Then `./bring --try
     BRANCH` for every other product, the one the base just took in among
     them: it tries the last commit, so it comes after the commit. Then
     `git push`, and step 1 again: the branch now holds all the base has,
     and nothing is changed on both sides.
   - *the two share no history*: add `--from COMMIT`, the commit that holds
     the tree the branch was started from.
3. **If it says brought**, it has run `./check` and printed its summary
   line and committed nothing. Read what it names: lessons "to be read
   together" came from the two sides under one label and may say the same
   thing or contradict each other, and nothing was decided about them. A
   lesson that should go, change or be folded into another is changed as any
   lesson is, on evidence, with its Source saying so.
4. `git commit` (the message is written, and lists what was named), then
   `git push`.
5. For each product branch named at the top of this file, and the branch
   just brought: `./bring --try BRANCH`. It says whether that product meets
   the base as it now is. If one does not, that goes to the person: the
   operation changes no product.
6. `git merge --abort` at any point before the commit puts everything back.

To check a merge someone made another way: `./bring --verify OURS THEIRS`
says whether the tree is what the rules give for those two commits. Where
the two left something to settle it says instead whether the settling kept
to its ground (L1310).

## How a new product starts from the base

The base is this branch: no `product/` and no `own/`. It holds practice,
the cards of the products there are, precedent, and no product's lessons,
cases or surface (L1701).

1. Work on the run's branch, `run/NNN-slug`, made from the base as the
   section above says, and run `./check`. It passes with only
   `always` in force. Every label of practice and the lessons it brings,
   each product by its count, and the questions asked before were put in
   front of the session at its start (L0041, L1401, L1403). The other
   products' own lessons are not in this tree (L1701).
2. Ask the person everything foreseeable in one round (L0004). What the
   product is and what it is built on are among the questions; offer the
   existing labels that seem to fit, and say which lessons each brings. All
   four products chose `web pages`, `local web server` and `python stdlib
   and sqlite on localhost`; the two that take money chose `money`. A
   question that is in the text as asked before is put as precedent: how
   many products answered, how, and "the same here?" (L1403). Count the
   questions, and those asked that way, for the record's measures (L1404).
3. Write `product/LABELS` from the answers, one label per line. A label no
   lesson carries fails the check, so a new kind of thing gets its label
   when its first lesson is written, not before.
4. Write `own/surface.json` for the product, with its label and program,
   and run `./check` again. The cases now in force fail: some because there
   is no product yet, and some because the surface does not yet say what
   they need. A case under a general label that turns out to know one
   product's pages is made general then (L0024), kept passing on the other
   products' builds, and named in the run record. Do not switch the label
   off to get past it. Run 006 did this for eight cases. Since run 015 the
   cases of L1501 to L1505 each read a part of the surface (`corrected`,
   `bounds`, `lists`, `clicks`, and `void` under `money`); each case says in
   words what its part must hold, and no other product's surface is here
   to copy from.
5. Lessons learned while building get the labels they deserve: the
   product's own name for its business rules, an existing label when the
   lesson would hold for another product too, `always` only for how the work
   is done. An `always` line goes in `CLAUDE.md`, a line of practice in
   `LESSONS.md`, and a line under the product's own name in `own/LESSONS.md`,
   with its file in `own/lessons/` and its case in `own/cases/` (L1701).
   After each lesson of the product's own, `./check --card` writes the
   product's card under `products/`; the check fails until it is right.
   Each takes the next number of the run (`./check --next`), and
   `runs/NNN-slug.md` is begun with the first, with its `## Measures`.
6. Each lesson's file says its state (L1402). One of the product's own that
   answers a question asked before: `candidate · asked before: NAME`, with
   the person's answer under it. Every other new lesson: `local`, with its
   event. A lesson of practice that this product met by a defect or a
   failing case gets one more line under its state, and is a candidate from
   its second product on. Nothing is written as `common`.
7. Before the last commit, `./check --tokens` and the minutes go into the
   record's measures.

For a rebuild test of a product, take `product/LABELS` and `own/` from its
branch into a run's branch made from the base and build from those: the
lessons and cases of the product are in `own/`, and nothing of its source
comes with them. No command does this yet; `./bring --try` does the same
with the whole of `product/`, in a scratch copy.

## What the thesis predicts, and what would count against it

- A session started here follows the lessons without being told to in the
  prompt. Against: it ignores them, or follows only the ones with a case.
- New knowledge from a run ends up as lessons, and the checkable ones get a
  case written before the fix. Against: lessons are added after the fact, or
  everything is marked prose.
- A second run of the same prompt, starting from the first run's lessons,
  asks fewer questions and repeats none of the recorded mistakes. Against:
  the same questions or mistakes come back.
- The cost of lessons and cases stays small next to the product. Against:
  it grows the way the planted builds did.

## Not yet decided

- The line `Accepted as common:` for L1501 to L1505, owed by the
  coordinating session.
- A stated bound for the pet shop's booking date, which L1502 now asks for
  (the last line but several of this list said so before there was a rule).
- Whether `web pages` is the right label for L1501 to L1504. Run 015 chose
  it because every product declares it and the rules are about forms,
  lists and pages; a label for "keeps records" would be truer for L1501
  and L1503 and would be in force for no product that exists.
- Whether cards should be files a program reads, with the answer written
  in by the session that hears it. L1507 gives a card its form and no
  machine checks it.
- Whether L1609's case should read a button too, and whether the four other
  surfaces should say how many cells hold two things. Today it reads every
  cell of "cards" and prints how many places it compared.
- Whether a hire shop's sale should be read by the cases of `money` as its
  expected charge, as run 016 did, or as the charge at return, which needs
  the clock moved.
- "The server sets every date" (four products) and the six `always`
  lessons that two products met: no card yet.
- Whether L1909 (a form says an input's bound in the words of the table
  of bounds) is practice under `web pages`. Run 019 kept it as the hall's
  own; the other five products were not tried against its case.
- Whether a surface may ask for a product to be started with arguments.
  Run 019 put `{today+N}` into `caselib.py` instead, because a case over
  HTTP starts a product on the machine's own day.
- What a ruling does beyond this. Versions of practice, a product pinned to
  one, a product that overrides and proposes, are the second half of what
  the four agents proposed and are not begun.
- A product's own case that now measures again what a general case
  measures (the eighteen lessons' cases were left whole).
- Whether a state should gate anything. Today a lesson of practice is in
  force for every product that chose its label, whatever its state: L1209
  is local, met by one product, and in force for four.
- Whether a new product's run should begin with no history, and whether
  the records of product runs should live beside their products with only
  their measures left here. Both narrow what L1701's case cannot see;
  neither was done in run 017.
- Whether the base should say what parts a surface has, now that no other
  product's surface is there to read.
- Whether a product's branch should become the base plus `product/` and
  `own/`. Today each holds `own/` beside the old tree it was built in.
- How work on an existing product starts (a review, a change): the base
  with that product's `product/` and `own/`. No command makes that tree.
- Whether "the case is written first" can be shown by a machine at all;
  `runs/017-separate-for-real.md` says what the smallest evidence would be.
- A product that answers a question asked before in another way. Its lesson
  is local and the precedent's sentence does not mention it; nothing counts
  dissent yet.
- Who supplies the tokens when a session forgets `./check --tokens`, and
  the use of sub-agents. A hook at the end of a session could write them;
  none does.
- What gives way when the base's start text passes 10,000 characters. Run
  014 took it from 8,865 to 4,856 by leaving out the products' own lessons
  (L1401). It now grows with practice, at about 170 characters a lesson,
  with products at about 30 each, and with questions asked before at about
  450 each; the last is the one to watch.
- Who runs `./bring --try` for the products on other branches, and what
  happens when one fails. Today: whoever brings a run, for every product
  named at the top of this file, and a failure goes to the person.
- Whether `./bring --try` should read the branches from the cards and try
  every product in one command. The cards hold them since run 017.
- Run 100: a lesson number holds runs 01 to 99.
- Whether the base should take a file both sides changed when git merges
  it without conflict. Today it never does (L1102).
- Whether the pet shop's branch takes the general cases and its surface.
  They pass on its build; the branch was not touched.
- Whether the cases under `web pages` may go on requiring a scrolling box
  with its last column held in sight at 800 px. L0026 does not ask for it;
  the wrong variants of two cases do (`runs/006-school-library.md`).
- Whether `money` should be made general. No second product has needed it.

- A stated bound for the booking date (L0025 has no row for it).
- Whether a lesson may need two labels at once. Today several labels mean
  any of them, and nothing has needed more.
- Whether to keep a tool that changes the source mechanically and lists the
  wrong builds the cases let through. Run 003 did this once by hand and
  kept no script.
- Whether "one program in `product/`" (L0006) should get a check again; it
  lost its only one in run 003.
- Whether `product/` should be deleted between runs of the same prompt (the
  rebuild test) or kept.
- Whether a sub-agent gets the lessons in force. The hook is not known to
  fire for one, and nothing here gives them to it.
- A size limit for `CLAUDE.md`. The check prints its size and enforces none.
  Run 008 took it from 11,931 bytes to 5,605 by moving out the lessons that
  are not `always` and the links; it now grows only with `always` lessons,
  and run 014 took it from 7,143 bytes to 9,214 with four of them.
- Whether a library lesson that holds five rules should be five lessons.
  Run 008 found that the library's cases are twice the pet shop's because
  its lessons hold twice the rules, at the same 14 lines a wrong variant.
- Whether the case of L0032 should send its 1,000 forms once and not ten
  times. It is 10 s of the check's 41.

## Runs

Each run adds a file under `runs/` and a line here.

- [001 pet shop](runs/001-pet-shop.md), 2026-11-19: 1 round of 14 questions, 11 lessons added (9 with a case), 2 defects found by hand.
- [002 pet shop, rebuilt](runs/002-pet-shop-rebuild.md), 2026-11-19: 1 round of 4 questions, 3 lessons added (all with a case), 1 defect found by hand, no old wrong variant rewritten.
- [003 wrong variants by behaviour](runs/003-variants-by-behaviour.md), 2026-11-19: no questions, 1 lesson added (with a case), 2 changed; cases only, 29 faults at the interface in place of 28 text replacements.
- [004 pet shop, rebuilt with no history](runs/004-rebuild-no-history.md), 2026-11-19: 1 round of 3 questions, 3 lessons added (all with a case), 1 defect found by hand, no inherited case changed.
- [005 labels](runs/005-labels.md), 2026-11-19: no questions, scaffold changed so lessons are switched on per product; 4 lessons added (3 with a case), 3 folded into one, the person's review of L0005 to L0022 recorded; lists became cards on a narrow screen, case first.
- [007 library review](runs/007-library-review.md), 2026-11-20: no questions, no prompt; 1 lesson reversed and 1 added (both with a case, case first), 1 defect found writing a case, 1 addition refused by an inherited case; the review the run was to record is not recorded, and why.
- [008 growth](runs/008-growth.md), 2026-11-20: no questions, no prompt, scaffold only; 3 lessons added (all with a case, case first), 3 amended; the check from 87 s to 41 s, `CLAUDE.md` from 11.9 KB to 5.6 KB, the sizes printed on every run; 1 defect found in the run's own case by its control.
- [009 loading](runs/009-loading.md), 2026-11-20: no questions, no prompt, scaffold only; 1 lesson added (with a case, case first), 2 amended; the lessons in force reach a session through a SessionStart hook and no command it is told to run; an included file tried on paper and rejected; three real headless starts seen.
- [006 school library](runs/006-school-library.md), 2026-11-20: 1 round of 14 questions, 9 lessons added (8 with a case), the second product; 8 cases made general and kept passing on the pet shop; 1 defect found in the scaffold and 1 in the product by hand.
- [011 parallel](runs/011-parallel.md), 2026-11-20: no questions, no prompt, scaffold only; 2 lessons added (both with a case, case first), numbered L1101 and L1102 by the new rule; `./bring` brings two branches from one base back in either order; 1 defect found by using it on the real branches, which share no history with the base; both real products tried against the base and passing.
- [010 library rebuild](runs/010-library-rebuild.md), 2026-11-20: no questions; the library rebuilt with no history, every inherited case passing on its first run, none changed; 1 lesson added (with a case, case first), from a defect found by reading screenshots.
- [012 canteen till](runs/012-canteen-pos.md), 2026-11-20: 1 round of 15 questions, 9 lessons added (8 with a case), the third product; every general case in force passed on the first build; 2 cases made general (L0008, L0042); 2 defects found in the product, one by reading a screenshot and one by holding a connection open, each given its case before its fix.
- [013 maintenance requests](runs/013-maintenance-requests.md), 2026-11-20: 1 round of 16 questions, 9 lessons added (8 with a case), a product built beside run 012's; L0042 made general on a recorded mistake that came back, as run 012 also did; then the base taken in, four marked files settled to one design, 1 lesson added about `./bring --verify` (case first), the three other products tried and passing.
- [014 separate and measure](runs/014-separate-and-measure.md), 2026-11-26: no questions, no prompt, the base changed and no product built; 4 lessons added (all with a case, case first); a new product's session is given practice and not other products' rules, 8,865 characters at the start became 4,856; every lesson given a state from its record, 25 local and 39 candidate and none common; 7 questions kept as precedent; every run record given its measures; 7 cards for the steward; the four products tried and passing.
- [015 rulings](runs/015-rulings.md), 2026-11-26: no questions, no prompt, the base changed and no product built; the steward's first rulings carried out: 5 lessons of practice from the cards ruled yes, each with a general case tried on the four products, 2 lessons about rulings (1 with a case); 5 questions left precedent and 2 stay, one of them ruled no and saying so; the start text from 4,843 characters to 3,778; the pet shop fails one of the five, for a bound its table does not state; the five are candidates until the session that heard the rulings writes their line.
- [016 tool hire](runs/016-tool-hire.md), 2026-12-07: 1 round of 11 questions, 2 of them as precedent; 9 lessons added (8 with a case), the fifth product; every case in force passed on the first build but two of the browser cases, on the layout at 800 px; 2 money cases widened for a sale of one line and L1506's case corrected, each on a failing case; 1 defect found by reading a screenshot, given its lesson of practice and its case before its fix.
- [017 separate for real](runs/017-separate-for-real.md), 2026-12-16: no questions, no prompt, the base changed and no product built; 2 lessons added (both with a case, case first): every product's own lessons, cases and surface left the base for `own/` on its product's branch, 42 lessons, 37 cases and 5 surfaces, and a card of each product stays; six cases that had read the products' rules out of the base failed and were changed; the five products tried, the pet shop failing L1502 as before and no other.
- [018 second rulings](runs/018-second-rulings.md), 2026-12-16: no questions, no prompt, the base changed and no product built; the steward's second rulings carried out: 1 lesson of practice from the card ruled accept (L1801, with a general case, case first), tried on the five products, the pet shop meeting it; its question left precedent and one stays, ruled no on five products; one commit to `own/` on each of five product branches, and the tool hire's branch brought to the layout of run 017; 1 defect found in `./bring` by that bringing, given a case before its fix.
- [019 hall booking](runs/019-hall-booking.md), 2026-12-16: 1 round of 11 questions, 1 of them as precedent; 9 lessons added (8 with a case), the sixth product, all its own and in `own/`; twelve of the nineteen general cases passed on the first build; `caselib.py` widened twice on failing cases, for a day after today and for the hours of a booking; 1 defect found by reading a screenshot, given its lesson and its case before its fix; the five other products tried, the pet shop failing L1502 as before and no other.
