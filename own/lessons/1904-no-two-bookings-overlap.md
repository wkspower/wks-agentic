# L1904 — Two live bookings of one room never overlap, whether made or corrected; one may begin when another ends, and another room is free at the same time

## Reason
This is what the system is for. A hall that lets the same room twice has
two groups at one door. A booking takes its room from its start up to, and
not including, its end: the next may start on that minute, and no time is
kept between them for setting up or clearing away. A cancelled booking
holds nothing. The rule holds for a correction as for a new booking: moving
a booking onto another is refused, and moving it within its own time is not
a clash with itself.

## Source
The person's answers 6 and 10 in run 019, 2026-12-16, accepted as
recommended with one typed word, "Accepted": two live bookings of the same
room that overlap are refused, back-to-back is allowed, no gap; room, day
and time can be corrected if nothing clashes. The person has not read this
file.

## State
local
- hall booking: the person's answers 6 and 10 in run 019

## What would be a regression
Two live bookings of one room that share a minute, by a new booking or by a
correction; a booking refused because it starts when another ends, or
because another room is taken then, or because a cancelled booking was
there.
