# L1907 — A booking's charge is its room's rate for its time, half a cent rounded up, set when its room, day or time is set; a payment is of that charge, one standing per booking, and while it stands the room, day and time stay and the booking is not cancelled

## Reason
The charge is the room's hourly rate times the hours booked, worked out by
the server in whole cents (L0008). Half an hour at an odd rate is half a
cent, and that is rounded up. The charge is set when the booking is made
and set again only when its room, day or time is corrected: a rate changed
later is for bookings made from then on, and the hirer keeps the price they
were told.

A payment records that the charge was paid, at the amount it then was, and
is never edited (L1505). So what the payment was for must not move under
it: while a payment stands, the booking's room, day and time cannot be
corrected and it cannot be cancelled. Voiding the payment, which asks first
(L1504), is how money given back is recorded, and after it the booking can
be changed, cancelled or paid again. The hirer's name, phone and purpose
can be corrected at any time. A room with a rate of 0.00 is free, and there
is nothing to pay.

## Source
The person's answer 3 in run 019, 2026-12-16, accepted as recommended with
one typed word, "Accepted": each room has an hourly rate, the server
computes the charge in whole cents, and a payment is recorded once and can
only be voided whole. Decided by the builder and not asked: the rounding of
half a cent, that the charge does not follow a later change of rate, that a
payment is always of the whole charge, that a standing payment holds the
booking's room, day and time and stops its cancelling, and that a cancelled
or free booking takes no payment. The person has not read this file.

## State
local
- hall booking: the person's answer 3 in run 019

## What would be a regression
A charge that is not the rate for the time, or that loses half a cent; a
charge that changes when the room's rate does; two standing payments on
one booking; a paid booking moved or cancelled without a void.
