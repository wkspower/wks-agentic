# L1404 — A run's record states its measures in one fixed place that a machine reads: the questions asked and how many of them as precedent, the defects found by looking with every case passing, the minutes, and the tokens as the session's transcript holds them; what the record does not say stays empty, and none is estimated

## Reason
Thirteen records each said how many questions were asked and how long the
run took, each in its own sentence, and none said what it cost. Whether
the next product asks fewer questions than the last could only be told by
reading them all.

Every `runs/NNN-*.md` has a section `## Measures` with these eight lines,
in this order, each a whole number or empty, and after ` · ` whatever the
number needs said:

    - questions asked:
    - of them as precedent to confirm:
    - defects found by looking, every case passing:
    - minutes, first command to last commit:
    - tokens in, not from cache:
    - tokens written to cache:
    - tokens read from cache:
    - tokens out:

`./check` refuses a record without them, and `./check --measures` prints
them for every run. Empty means the record does not say. A number nobody
measured is not written: an estimate in this place would be read as a
measure by the next machine.

**Tokens.** A session in Claude Code can read its own use: every answer of
the model is a line of the session's transcript, a JSON Lines file under
`~/.claude/projects/`, named by `CLAUDE_CODE_SESSION_ID`, and the line
holds the `usage` the API returned for it. `./check --tokens` adds them up,
each answer once, and prints the four lines. It is run before the last
commit, so it leaves out the turn that commits its result. It does not
know what a sub-agent used unless that is in the same file, what the
service used that wrote no line there, or what was used before a transcript
the container lost. It is what the transcript holds, not the bill.

The idea is the eight numbers, kept apart from prose, and that an empty
place is better than an estimate. The transcript and the command are this
medium: another one would be asked for the same four numbers.

## Source
The coordinating session's instruction for run 014, 2026-11-26, which arrived as an automated notice and says itself that it is not the person's. The person's own words, as that notice reports them: of a set of proposals made by four agents that had not read this repository, "it seems to be the right track"; and "totally agreed" to the coordinating session's plan to do a first step called "separate and measure" here, as a transitional home, the medium left for later. That instruction: "Each run record states, in a fixed place that a machine
reads: the questions asked, and how many were asked as precedent to
confirm; the defects found by looking with every case passing; the minutes
from first command to last commit; and tokens. For tokens, find out what a
session here can know about its own use and report it. If it cannot know,
say so plainly [...] do not estimate." What a session can know is real
data, read in this session on 2026-11-26 with Claude Code 2.1.332: its own
transcript, with a `usage` on each of the model's answers (`input_tokens`,
`cache_creation_input_tokens`, `cache_read_input_tokens`, `output_tokens`),
the same answer written once for each part of it. The four token lines,
the form of the section and the command are this run's. The person has not
seen this lesson.

## State
local
- the scaffold: the coordinating session's instruction, and this session's own transcript, run 014

## What would be a regression
A record with a measure in prose only; a number that was estimated; tokens
counted twice for one answer.
