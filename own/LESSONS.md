# The hall booking's own lessons

One line per lesson, in the form `CLAUDE.md` describes. These are the
specification of the room booking system of a community hall: every label is
its name, they are kept beside its build and in no other tree (L1401, L1701).

- **L1901** [hall booking] The hall's booking secretary alone uses it, at one desk and with no login; no hirer touches it, and every day is written YYYY-MM-DD. · prose: no program can tell who sits at the desk
- **L1902** [hall booking] The bounds of every input are the table in this lesson's file; a choice from a list is held to its list by the server, and the hall has at most 50 rooms.
- **L1903** [hall booking] A room is a name, a capacity and an hourly rate; it is withdrawn from booking and returned, takes no new booking while withdrawn, and keeps the bookings it has.
- **L1904** [hall booking] Two live bookings of one room never overlap, whether made or corrected; one may begin when another ends, and another room is free at the same time.
- **L1905** [hall booking] A weekly repeat is made as separate bookings seven days apart, all or none: if one week clashes or falls past the last day, nothing is stored and the refusal names the days.
- **L1906** [hall booking] A booking is confirmed when made; cancelling it frees its time and keeps it on record, and it comes back only while that time is still free.
- **L1907** [hall booking] A booking's charge is its room's rate for its time, half a cent rounded up, set when its room, day or time is set; a payment is of that charge, one standing per booking, and while it stands the room, day and time stay and the booking is not cancelled.
- **L1908** [hall booking] The first page is one day: its bookings in order of time and what each room has free; what is to come, what is past or cancelled, a search by hirer whatever the capitals, the rooms and the payments have a page each.
- **L1909** [hall booking] Where a form says the bound of what is typed into it, it says it in the words of the table of bounds.
