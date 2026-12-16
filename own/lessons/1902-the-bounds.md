# L1902 — The bounds of every input are the table in this lesson's file; a choice from a list is held to its list by the server, and the hall has at most 50 rooms

## Reason
L1502 asks that every input have a stated bound, all in one table. This is
the table. The numbers are the hall's own.

| Input | Bound |
|---|---|
| Room name | 1 to 60 characters |
| Capacity | a whole number, 1 to 1000 |
| Hourly rate | 0.00 to 1000.00, at most two decimals, no sign |
| Rooms | at most 50, withdrawn ones counted |
| Room of a booking | one of the rooms not withdrawn; the room it already has may stay |
| Day of a booking | YYYY-MM-DD, a real day, from today to 365 days ahead |
| Start and end | on the half hour from 08:00 to 22:00, the end after the start, both in one day |
| Hirer | 1 to 60 characters |
| Phone | 5 to 20 characters: digits, spaces and + - ( ), a digit among them |
| Purpose | up to 200 characters, may be empty |
| Weeks | a whole number, 1 to 52; every week within the 365 days |
| Day shown | YYYY-MM-DD, a real day, from 2000-01-01 to 2099-12-31 |
| Search | 1 to 60 characters |

What is typed is taken without the spaces around it. A search for nothing
shows the page with only its form. A room, a start and an
end are chosen from lists, so a browser cannot send another value; a program
can, and the server refuses it as it refuses a typed one. The shortest
booking is half an hour because the list has no shorter step.

## Source
The person's answers 5, 7, 8, 9 and 11 in run 019, 2026-12-16, accepted as
recommended with one typed word, "Accepted": 08:00 to 22:00 on the half
hour, at least 30 minutes, within one day; from today to 365 days ahead;
names 1 to 60, phone 5 to 20, purpose up to 200, capacity 1 to 1000, rate
0.00 to 1000.00, at most 50 rooms; weekly for up to 52 weeks. Decided by the
builder and not asked: which characters a phone may hold, the bound of the
day shown and of the search, that a withdrawn room counts among the 50, and
that the weeks of a repeat must all fall within the 365 days. The person has
not read this file.

## State
local
- hall booking: the person's answers 5, 7, 8, 9 and 11 in run 019

## What would be a regression
An input with no row here; a value outside its row that is stored; a
fifty-first room; a start at a quarter past, or an end at or before its
start, taken from a program that sends what the lists do not hold.

The general case of L1502 tries each typed input inside and outside its
row. This lesson's case tries what that one does not: the number of rooms,
and the room and the times, which are chosen and not typed.
