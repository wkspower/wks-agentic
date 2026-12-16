# L1603 — The deposit is taken when a tool goes out and the charge is set against it when it comes back

## Reason
Nobody knows at the counter how long a tool will really be kept, so the
charge cannot be taken in advance without being wrong half the time. What
can be taken is the deposit: the tool's own, in cash or by card, recorded
by the method and nothing more (no terminal is driven).

When the tool comes back the server computes the charge: the days kept,
counted from the day out to the day back with one day at least, times the
daily rate the hire was made with. Out Monday and back Tuesday is one day;
back the same day is one day. There is one rate a day per tool, tax
included, and no weekly or weekend rate. A tool whose rate is corrected
later charges its new rate to new hires only.

The charge is set against the deposit and the page says the one thing the
person at the desk must do: collect the difference, or give it back, by
the method the deposit was paid with. Returned damaged, the days are
charged, the whole deposit is kept and the unit goes to repair. Lost, the
hire ends that day, the days are charged, the deposit is kept and the unit
is marked lost. No other damage charge is typed.

A hire records what it was made with and what its end computed (rate,
deposit, days kept, charge, deposit kept, what was collected or given
back), and none of it comes from a form (L1505).

## Source
The person's answer 6 (how a hire is priced), 7 (when money is taken) and 8 (damaged or lost) in run 016, 2026-12-07. The question was put with a recommendation and answered, with the ten others of the round, by one typed word: "Accepted". They saw the recommendation, a few lines, and not this file (L0037).

Decided by the builder and not asked: the hire also records an expected
charge when it is made, the days asked for times the rate, shown on its
page; that is the amount the general cases of `money` read.

## State
local
- tool hire: the person's answers, run 016 (answers 6, 7 and 8)

## What would be a regression
A charge taken from a form; a day counted that was not kept, or a
same-day return charged nothing; a hire charged at a rate set after it was
made; a damaged or lost tool whose deposit goes back; a return page that
does not say what to collect or give back.
