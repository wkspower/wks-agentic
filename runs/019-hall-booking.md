# Run 019 — hall booking, the sixth product

- **Prompt:** `prompts/006-hall-booking.md` ("Build a room booking system for a community hall.")
- **Branch:** `run/019-hall-booking`, 2026-12-16, started from the base (the lessons and cases after run 018, no
  product). The prompt arrived as an automated notice that said of itself that it was not a typed message; it was
  taken as the prompt file this branch is named for. The session was created by another session, which was sent
  one message when the questions were out.
- **The lessons at the start:** the session had the text "Lessons at the start of this session" from the hook
  before its first action, with no step of its own (L0041). It listed sixteen lessons of practice under four
  labels (L0006, L0007, L0008, L0012, L0014, L0026, L0035, L0042, L1209, L1501 to L1505, L1609, L1801), five
  products each by its name and a count, one question asked before, and the next number, L1901. It held no line of
  a lesson that is one product's own, and `LESSONS.md` here holds none.
- **What it read of other products.** `HANDOFF.md` whole, as `CLAUDE.md` asks: its account of runs 006 to 016 names
  rules of the other products in prose (a lost copy of the library, the drawer of the tool hire shop), as L1701's
  file says it does. The first forty lines of `runs/016-tool-hire.md`, for the form of a record. The states of
  four lessons of practice, where each product's event is one line. No product's branch was opened; the five were
  tried with `./bring --try`, which prints summary lines only.

## Measures
- questions asked: 11
- of them as precedent to confirm: 1
- defects found by looking, every case passing: 1 · L1909, read in a screenshot of the booking form at 390 px
- minutes, first command to last commit: 93 · from the transcript's first answer, at 15:28 UTC, to the clock when the last check ended, the commit following at once; the wait for the answer to the questions is in them and was not measured apart
- tokens in, not from cache: 78
- tokens written to cache: 265089
- tokens read from cache: 9864822
- tokens out: 120144

From `./check --tokens`, run before the last commit: 40 answers of the model in the session's transcript, between
15:28 and 16:56 UTC. What the record, the last check, the last commit and the last message used is not in them.

## Questions

One round of 11 questions, each with a recommendation, asked before anything was built (L0004). Answered with
one typed word, "Accepted". No question after that.

One was asked as precedent (L1403): who uses it, with "five products answered this way" and how, and "the same
here?". Ten were the hall's own: what it is built on (the three labels all five products chose, with the lessons
they bring); whether it handles money (`money`, a rate an hour, a payment voided whole); which rooms; what hours
can be booked; what counts as a clash; how far ahead; what is recorded about the hirer; repeat bookings; whether a
booking can be changed or cancelled; which pages and which bounds.

Nothing was asked that L1501 to L1505, L1609 or L1801 answer: not whether a record can be removed, whether inputs
have bounds, what a long list shows, whether a change asks first, whether a payment can be edited, or where the
day of a record comes from. The numbers of the bounds, the lists and the changes of state were asked, as its own.
Runs 006, 012, 013 and 016 asked 14, 15, 16 and 11.

## Lessons added

Nine, L1901 to L1909, all the hall's own, in `own/`. Eight have a case; L1901 is prose.

| Lesson | From | Case | State |
|---|---|---|---|
| L1901 who uses it | answer 1, as precedent | prose | candidate · asked before: who uses it |
| L1902 the bounds, one table | answers 5, 7, 8, 9, 11 | the room limit and what is chosen from lists | local |
| L1903 a room is withdrawn and returned | answer 4 | yes | local |
| L1904 no two bookings overlap | answers 6, 10 | yes | local |
| L1905 a weekly repeat is all or none | answer 9 | yes | local |
| L1906 cancelled frees the time | answer 10 | yes | local |
| L1907 the charge and its payment | answer 3 | yes | local |
| L1908 the pages | answer 11 | yes | local |
| L1909 a form says the bound as the table does | a defect read in a screenshot | yes | local |

**Case first, as it happened.** L1901 to L1908, the surface and the seven cases were written before any line of
the product and committed before it (`ad3f095`); the check then failed 26 cases, each on "the shop did not start".
That failure shows only that there was no product. The product was then written in one piece while that check
ran, and was first run against the cases afterwards. L1909's case was written after its defect was seen, was
seen to fail on the build, and was committed failing (`d00a339`) before the labels were changed (`1abd07e`).

**What the own cases needed changing once the build ran.** Three of the seven, each a defect of the case and none
of the product: L1908's expected the bookings of a day in an order that was not by time (the case was wrong, the
page right), and one of its faults rebuilt the page badly; a fault of L1906's counted its act in a place the case
never reached. L1907's had a line in a fault that did nothing.

**No lesson of practice was added.** L1909 holds for any product with a table of bounds and was kept as the
hall's own, because its case was born here and no other product was tried against it (L0024). Whether it should
be practice under `web pages` is a question for the steward.

## What the run changed in the scaffold

- **`caselib.py`, two widenings, each on a failing case.** (1) What a case sends in a form may say `{today}` and
  `{today+N}`, as `caselib.js` already read them: the hall takes a day a person chooses, from today to a year
  ahead, and a day written out in a surface would be refused once passed. The case of L1501 failed on
  `'day': '{today+5}'` answered 400. (2) In `caselib.sell`, a post made before a sale may say `{10+n}`, 10 and how
  many, added: a booking's how many is its hours, from a start to an end entered before the payment, and not a
  number typed with the sale. The case of L0008 failed on `'end': '{10+n}:00'` answered 400. Both lines are in the
  states of L0008 and L1505.
- **No general case was changed.** All nineteen under the four labels read the hall's surface as they are.
- `products/hall-booking.json`, written by `./check --card`.

## The other products and what changed here

`./bring --try`, each against this tree at `1abd07e`, on 2026-12-16:

- pet shop (`origin/run/005-labels`): fails L1502, the input `date` on `/appointments` with no row in its table,
  as since run 015, and no other.
- school library (`origin/run/010-library-rebuild`), school canteen (`origin/run/012-canteen-pos`), maintenance
  requests (`origin/run/013-maintenance-requests`), tool hire (`origin/run/016-tool-hire`): each meets what is here.

So the two widenings of `caselib.py` changed nothing for the five.

## The check at the end

`lessons 50 · in force 50 · not in force 0 · with a case 43 · prose only 7 · cases run 46 · cases not run 0 · product: hall booking, web pages, local web server, python stdlib and sqlite on localhost, money · product 761 lines · cases in force 4794 lines (6.3 to 1) · at the start of a session CLAUDE.md 11483 bytes and 4533 characters from the hook (3741 with no product) · 131 s`

Labels declared: `hall booking`, `web pages`, `local web server`, `python stdlib and sqlite on localhost`, `money`.

On the first run against the build, by hand: the cases of L0006, L0007, L1209, L1501, L1502, L1504, L1505, L1801,
L0012, L0026 (the cards), L0035 and L1609 passed once the two widenings were in. Five did not: L0014 (the form
that corrects a booking showed the day's example, and sending it moved the booking onto another: the example was
taken off forms that arrive filled), L1503 (the case's own data: 205 payments of 10.00 make a total of 2050.00,
in which its fault could not hide the count; the rate became 7.00), three browser cases on a phone of 21
characters in the surface, and L0018 (its fault was not refused until the names it enters were shorter).

## Driven by script and read (L0013)

The sample hall, in Chromium, at 1100 px and 390 px: every page in a screenshot, read. Then as a person would: a
repeat of three weeks into a day the fair has the Main Hall (refused, the day named; Back held the hirer, the
weeks and the room), the same in another room (made, the day shown), Cancel on a paid booking (no such button),
a day forward from the first page and "Book a room" on it (the form arrived holding that day), a hirer with
accents found by a search without capitals, Restore on the past list, a room withdrawn, and the list of what is
to come at 800 px.

One defect was found that way, with every case passing: the booking form said the phone was "5 to 20 digits".
L1909. Two things were changed without a lesson, being wording: "1 bookings match" and "1 payments recorded".
One thing was added: the link from a day to the booking form, holding that day.

## Decided by the builder, not asked

1. Half a cent of a charge is rounded up.
2. A charge is set when the booking is made and again only when its room, day or time is corrected; a rate
   changed later does not reach the bookings already made.
3. A payment is always of the whole charge; there is no part payment and no amount to type.
4. While a payment stands, the booking's room, day and time cannot be corrected and it cannot be cancelled; the
   void comes first. Its hirer, phone and purpose can be corrected at any time.
5. A cancelled booking, and one in a room whose rate is 0.00, takes no payment.
6. Which characters a phone may hold, and that it holds a digit.
7. The bound of the day shown (2000-01-01 to 2099-12-31) and of the search (1 to 60 characters).
8. A withdrawn room counts among the 50, keeps its bookings, and a booking in it can be corrected where it is.
9. Two rooms may carry the same name. The case of L0007 sends the same form three times and expects three rows,
   and the room is the only thing here that can be entered twice alike.
10. A repeat that runs past the 365 days is refused whole; nothing cancels or corrects a whole series at once.
11. The start and the end are chosen from lists, not typed; the server holds them to the lists all the same.
12. A room can be booked today for a time of day that has already gone: the rule is by day.
13. A booking whose day is past can still be paid, cancelled, and corrected in its hirer; its room, day or time
    only into a day that can be booked.
14. A cancelled booking comes back whatever its day, and into a withdrawn room too.
15. The day shows each room's free times as text, not as a grid, and shows that day's cancelled bookings, marked.
16. The search looks through every booking, past and cancelled too, and folds capitals and accents' case.
17. After a click on a list the person is sent back to the list they clicked on.
18. The forms show one example where a form arrives empty and none where it arrives filled; the booking form
    shows only the day's, because the case of L0014 sends every example as a booking of one time.
19. The name in the bar is "Community hall": "Hall booking" there was taken by the case of L0012 for the link
    "Book".
20. `--today`, `--sample`, the file `hall.db` beside where it is started, port 8000.
21. L1909 is the hall's own and not practice; the two widenings of `caselib.py`.

## Time and sub-agents

No sub-agent. The check takes about 135 s with the hall; it was run in full four times and the five tries of
the other products took about 22 minutes together.

## What was not verified

- The person has not used the hall, and has read none of L1901 to L1909, the surface or this record.
- Only Chromium, headless, at fixed widths; no phone, no other browser, no printing.
- A day that changes while the product runs: every case runs within one day, or on a day given with `--today`.
- Two people at once: there is one desk, and one lock around every change; no case sends two changes together.
- Several faults of the hall's own cases answer in the product's place with another status and store nothing;
  they show that the case reads the answer, not that it would catch every wrong build.
- The hall's bounds were tried at their edges by the case of L1502 from the surface; the surface was written by
  the same session as the product.
- Whether the sixth answer to "who uses it" changes its ruling: the check now prints "ruled no on 5: 1 more
  answered since". That is for the steward.
