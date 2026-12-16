# Lessons and cases

This branch tests one thesis:

> Lessons with their reasons kept the way torre does it, and every lesson
> that can be checked by a machine also turned into a case.

A *lesson* is one sentence that changes what the next session does, kept with
the reason for it and the event that taught it. A *case* is a program that
passes or fails and prints what it measured. Code built here is disposable;
the lessons and the cases are what lasts.

## Where things are

| Path | Holds |
|---|---|
| `CLAUDE.md` | This file. Read at the start of every session. One line for each lesson that is `always` in force. |
| `LESSONS.md` | One line for every other lesson of practice, with its labels. The ones in force are given to a session at its start. |
| `own/` | Only where a product is built: what is that product's own, its specification (L1401, L1701). `own/LESSONS.md` its lines, `own/lessons/` their files, `own/cases/` their cases, `own/surface.json` what a case under a general label may know about it. Never brought to the base. |
| `products/` | One card per product there is: its name, its branch, the numbers of its own lessons, the questions it answered. Written by `./check --card`, never by hand (L1702). |
| `.claude/settings.json` | The hook that gives a session the lessons in force at its start, by running `./check --start`. |
| `lessons/` | One file per lesson of practice, `lessons/NNNN-*.md` for LNNNN: the reason, the source, its state and the events behind it (L1402), what would be a regression. |
| `precedent/` | One file per question that products of two or more answered: the question and how it was answered. Evidence for the person, never in force (L1403). One ruled yes has left for a lesson of practice; one ruled no says so (L1506). |
| `rulings/` | The person's rulings, each file written by the session that heard them: what they saw, their words. No other session writes here (L0037). |
| `cases/` | The cases of those lessons. Each says in its first lines which lesson it is a case of; most are `cases/NNNN-*`. |
| `caselib.py`, `caselib.js` | What the cases share: start the product, put a fault in front of it. |
| `check` | Proves the lessons, their files and their cases stay linked, and runs the cases in force. |
| `bring` | Takes into this branch what another branch learned, by rule; the only way a run's lessons reach the base (L1102). |
| `HANDOFF.md` | State of the work and how to resume. Read it second. |
| `product/` | Whatever a run builds. May be deleted and rebuilt at any time; `own/` stays. |
| `product/LABELS` | What the product is: the labels it chose, one per line. No product, no labels. |
| `prompts/`, `runs/` | The prompts under test and what each run showed; each record states its measures under `## Measures` (L1404). |

## What a session does

- **The lessons in force are in front of you with no step to take** (L0041).
  The ones below hold for every product. A hook adds the others in force for
  the product in `product/`; with no product, every label of practice and
  the lessons it brings, each product by its name and a count, and the
  questions products answered before (L1401, L1403). The text begins
  `Lessons at the start of this session`. If you have no such text, the hook did not run here: say so
  first, and take the text from `./check --start`.
- **When something is learned, it becomes a lesson before the work goes on.**
  Learned means: the person decides or corrects something, a defect is found,
  or an approach is tried and rejected. Write `lessons/NNNN-slug.md` and add
  its line: below if it is `always`, in `LESSONS.md` if not. A lesson that
  is the product's own, every label its name, goes in `own/` with its file
  and its case, and `./check --card` is run after it (L1701, L1702). Its number is
  the run's and its place in it (L1101): the text at your start says the
  next one, and so does `./check --next`. The run's record,
  `runs/NNN-slug.md`, is begun with its first lesson.
- **A lesson line is its number, its labels and its sentence**, and nothing
  its number gives: no link to its file or its cases (L0039). The labels are
  in square brackets after the number: `always`, or one or more plain labels
  separated by commas. There is no list to choose from; reuse a label when
  it fits and write a new one when none does. A lesson is in force when it
  is `always` or the product declared one of its labels in `product/LABELS`.
  Follow the lessons in force; the others are kept for the product that
  switches them on (L0023).
- **If a machine can check it, write the case first.** Its first lines say
  `Case of lesson LNNNN`. See it fail, then fix. If no machine can check it,
  end the line with `· prose:` and say why not.
- **A lesson's file says its state** (L1402): `local` when it is written,
  with the event behind it; `candidate` when a second product met it, or
  when it is the product's own answer to a question in `precedent/`. No
  session writes `common`: that is a person's ruling, recorded as L0037 asks.
- **A question in `precedent/` is asked as precedent** (L1403): "four
  products answered this way; the same here?", and counted apart in the
  run's measures (L1404). `./check --tokens` gives the four token lines.
- **A ruling is the person's, in `rulings/`.** What it changes in the tree
  points there and repeats none of their words (L1506); a card for a ruling
  has the form in `lessons/1507-*.md`.
- **A lesson or a case changes only on evidence from outside**: the person,
  real data, or a case that fails. Say which in the lesson's Source.
- **Run `./check` before saying the work is done**, and report its summary
  line. It runs each case once, in a copy of the tree without the product's
  source (L0038); a case run by hand is run from the repository root.
- **Nothing is copied or merged by hand between branches** (L1102).
  `./bring OTHER` takes in what another branch learned and says what it
  refuses; `HANDOFF.md` has the steps.
- **Keep this file short.** One line per lesson. Reasons live in `lessons/`.

## Lessons

- **L0001** [always] A check that measured nothing has failed; every check prints what it measured.
- **L0002** [always] A wrong variant is kept as a small change applied when the check runs, never as a full copy.
- **L0003** [always] Agreement between agents of the same model is not evidence that something is right. · prose: no program can tell where a claim's evidence came from
- **L0004** [always] Before building, ask the person everything foreseeable in one round, each question with a recommendation. · prose: whether a later question could have been foreseen is a judgement
- **L0013** [always] Done means every case in force passes, the agent drove the product by script as a person would and read what came out, and what was not verified is said; none of that is the person using it. · prose: what the agent saw in its own screenshots is not a program's result
- **L0019** [always] A wrong variant is a fault put at the product's interface when the case runs; no case names, reads or edits the product's source.
- **L0023** [always] A lesson says when it applies in plain labels, a product declares the labels it chose, and only `always` and those are in force.
- **L0024** [always] A case is born in the product that needed it, and is made general only when a second product needs it. · prose: whether a second product needs a case is a judgement
- **L0034** [always] What the cases know about a product is in its surface, `own/surface.json` beside its build, found through `product/LABELS`; nothing the cases share remembers a product of its own.
- **L0037** [always] A record of the person's approval says what they saw and how they said it. · prose: no program can tell what a person read
- **L0038** [always] The check runs every case once, on a copy of the tree with the product's source taken away, and prints the seconds each took.
- **L0039** [always] A lesson line holds only what its number does not give; this file lists the `always` lessons and `LESSONS.md` the others.
- **L0040** [always] The summary line of the check says the lines of the product and of the cases in force; no limit is set.
- **L0041** [always] What must happen at the start of a session is done by tooling: a hook puts the lessons in force for the product in front of the session, and nothing depends on the session running a command.
- **L1101** [always] A lesson's number is its run and its place in it, L1203 for the third lesson of run 12; the plain sequence ended at L0042, and no number is given twice or changed.
- **L1102** [always] What a run learned comes back through `./bring`, never by copying a tree: what one side changed is taken, and what both changed is refused where no product can prove the result, and named.
- **L1310** [always] A settled bring is still verified: what was taken from the other side is as that side has it and no marker is left, and what this side alone had changed may change in the settling and is named.
- **L1401** [always] A product's own lessons are its specification and are shown to no other product: a lesson is a product's own when every label it carries is a product's name, and a session with no product is given common practice in full and, of each product, its name and how many lessons it holds.
- **L1402** [always] Every lesson has a state in its file, from the events its record holds: local, candidate once a second product met the same event, common only by a steward's ruling recorded as L0037 asks, or retired.
- **L1403** [always] A question that earlier products answered is put to the person as precedent, saying how many products answered it and how, with the same answer offered; precedent is evidence shown to the person and is never in force.
- **L1404** [always] A run's record states its measures in one fixed place that a machine reads: the questions asked and how many of them as precedent, the defects found by looking with every case passing, the minutes, and the tokens as the session's transcript holds them; what the record does not say stays empty, and none is estimated.
- **L1506** [always] A question the steward has ruled on says so where it is kept: ruled yes, it leaves `precedent/` and is given as its lesson of practice, named by the products' own lessons it carries; ruled no, its file says so, on how many products and where the person's words are, and it is still asked.
- **L1507** [always] A card put to the steward is one claim in the words that would be written, shown as it is and not as a summary, with any part that fewer products met on a card of its own; it is answered `accept` or `keep asking`, any other word is asked again before anything is written, and a view shown beside it is given in those same two words. · prose: whether a sentence holds one claim is a judgement, and what a person was shown happens outside this tree
- **L1701** [always] A product's own lessons, their cases and its surface are in `own/` beside its build and in no other tree: a tree with no product holds none of them, and `./bring` takes none.
- **L1702** [always] What a tree keeps of each product is its card under `products/`: its name, its branch, the numbers of its own lessons, the questions asked before that it answered and the lessons of practice that carry its rules; `./check --card` writes it from `own/`, the check holds it to that wherever `own/` is, and a number on a card is never given again.
