# L1402 — Every lesson has a state in its file, from the events its record holds: local, candidate once a second product met the same event, common only by a steward's ruling recorded as L0037 asks, or retired

## Reason
A lesson born in one product and a lesson four products have each paid for
looked the same: a line and a label. So did a lesson the person ruled on
and one nobody has read. The state says which it is, from the record and
not from how general the sentence sounds.

| State | Means | In the record |
|---|---|---|
| local | One product met it. In force there, with no gate. | Events of one product, or of none. |
| candidate | A second product met the same event. Nobody has ruled. | Events of two products or more; or, for a product's own lesson, the same question answered by another product (L1403). |
| common | A steward accepted it as practice, after its case ran against the products it applies to. | A line `Accepted as common:` that says who, when, what they saw and how they said it (L0037). |
| retired | It never fires, or another replaced it. | A line `Retired:` that says which. |

An event is one of three things, of one product: the person's answer for
it, a defect found in it, or the lesson's case failing on its build. A case
that passes on a product's first build is not an event: the lesson held
there, and nothing was learned.

The state is the section `## State` of the lesson's file. Its first line
is the state, and for a product's own lesson that is a candidate, the
questions it answers (`candidate · asked before: NAME; NAME`, each a file
in `precedent/`). Under it, one line for each one that met it and how:
`- school library: a defect found by reading a screenshot, run 010`.
`./check` refuses a file with no state, a state that is none of the four, a
candidate with the events of one product, a local lesson with the events of
two, and a common or retired lesson without its line. It prints how many
lessons are in each state.

**The state changes nothing that is in force.** A lesson under a label of
practice is in force for every product that declares the label, whatever
its state, as before this run (L0023). So a lesson can be local and in
force for four products: that is what the table of run 014 shows, and it
is for the steward, not for the check, to do something about.

Nothing here moves a lesson to common. No tool writes `Accepted as
common:`; a person's ruling does, recorded by whoever hears it.

The idea is the four states, the events, and that only a ruling makes a
lesson common. A section in a Markdown file is this medium.

## Source
The coordinating session's instruction for run 014, 2026-11-26, which arrived as an automated notice and says itself that it is not the person's. The person's own words, as that notice reports them: of a set of proposals made by four agents that had not read this repository, "it seems to be the right track"; and "totally agreed" to the coordinating session's plan to do a first step called "separate and measure" here, as a transitional home, the medium left for later. The four states and what each means are from that instruction, which gives
them as what the four agents converged on, and it asks that the check know
the state and that each be decided "from the record, not from opinion:
which products met it, and how (a defect, a person's answer, a case that
failed)". Four agents of one model agreeing is not evidence that the states
are right (L0003); the instruction is the ground. This run's: what counts
as an event and what does not, that an `always` lesson's events are counted
the same way, that an acceptance recorded before states existed is not a
ruling as common, and where the state is written. The person has not seen
this lesson.

## State
local
- the scaffold: the coordinating session's instruction, run 014

## What would be a regression
A lesson with no state, or with one the record does not carry; a lesson
made common by a session; a state that switches a lesson on or off.
