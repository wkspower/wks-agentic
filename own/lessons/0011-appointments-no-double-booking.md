# L0011 — Grooming has one groomer and one-hour slots: an appointment belongs to a pet, and a taken slot is refused

## Reason
With one groomer, two pets in one slot is the error that matters. Slots start
on the hour, first 09:00, last 17:00, every day. A cancelled appointment stays on record and frees its slot. A date
before today is refused.

## Source
The person, run 001, 2026-11-19 (answer 11). The hours were the builder's
choice; the person saw them and kept them in run 002, 2026-11-19 (answer 2
of 4).
Accepted by the person on 2026-11-19 (run 005), from a one-line summary of this lesson given in another session; the person has not read this file.

## State
local
- pet shop: the person's answer, run 001 (answer 11); the hours kept in run 002

## What would be a regression
Two live appointments in one slot, an appointment with no pet or for a pet
that does not exist, a time off the hour accepted, or a cancelled appointment
still blocking its slot.

## Owed a second look by the person
The hours (09:00 to 17:00, on the hour, every day) stay as built. The person
said on 2026-11-19 (run 005) that they will look at them again; until then
they are not to be changed and not to be asked about.
