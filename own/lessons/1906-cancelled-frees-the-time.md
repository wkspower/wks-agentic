# L1906 — A booking is confirmed when made; cancelling it frees its time and keeps it on record, and it comes back only while that time is still free

## Reason
There is no provisional state: what is in the diary is let. A hirer who
withdraws is cancelled with one click (L1504), the room is free again at
once, and the booking stays on record with the day it was cancelled,
because who had the room and gave it up is asked about later. A click made
by mistake is undone the same way, unless someone else has the time by
then: the later booking stands, and the cancelled one stays cancelled.

## Source
The person's answer 10 in run 019, 2026-12-16, accepted as recommended with
one typed word, "Accepted": cancelling is one click, frees the slot, stays
on record, and can be undone while the slot is still free; no provisional
state. The person has not read this file.

## State
local
- hall booking: the person's answer 10 in run 019

## What would be a regression
A cancelled booking that still holds its time or leaves the record; one
that is brought back over a live booking; a booking cancelled twice.
