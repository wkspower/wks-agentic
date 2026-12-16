# The lessons that are not `always` in force

One line per lesson, in the form `CLAUDE.md` describes. No session reads this
file whole: a hook gives each session, at its start, the lines in force for
the product in `product/`, or with no product every label of practice and
its lines (L0041). `./check --lessons LABEL` prints the lines a label brings.

Every lesson here is practice. A product's own lessons, those whose every
label is the product's name, are its specification: they are in `own/`
where the product is built and in no other tree (L1401, L1701). What this
tree keeps of each product is its card under `products/` (L1702).

- **L0006** [python stdlib and sqlite on localhost] The web app on localhost is the only way in, on Python's standard library and one SQLite file.
- **L0007** [local web server] A request from another site, or to another host name, is refused.
- **L0008** [money] Money is whole cents, and every input has a stated bound.
- **L0012** [web pages] What a person does in the forms is checked in a real browser, and a missing browser fails.
- **L0014** [web pages] Every example a form shows is a value that form accepts.
- **L0026** [web pages] On a narrow screen a list is shown as stacked cards, not as a table: nothing scrolls sideways, is crushed or breaks in two, and each row's actions are in sight, from 320 px up with the longest names allowed.
- **L0035** [web pages] After a refusal, going back shows the form with what was typed, except a field that is scanned into, which comes back empty; the refusal page promises only what holds.
- **L0042** [web pages] Where a list is a table it fits its box with ordinary names: no text of a row is under the column of buttons held in sight.
- **L1209** [local web server] A connection that is open and sends nothing holds nobody up: the next request is answered all the same.
- **L1501** [web pages] What a person typed can be corrected, and nothing is ever removed.
- **L1502** [web pages] Every input has a stated bound, all of them in one table in the product's own lesson, and what is outside it is refused.
- **L1503** [web pages] A list that only grows shows its latest 200 and says how many there are; a search shows the first 200 matches and says how many; what is still open is shown in full; `/export.json` holds everything.
- **L1504** [web pages] Undoing a record of money asks first, on a second page that shows it; every other change of state is one click on the list, with no question page; and opening an address changes nothing.
- **L1505** [money] A sale is recorded with the amount the server computed and is never edited: it is voided whole, once, and stays on record.
- **L1609** [web pages] Where a cell of a list holds two things, they are read apart at every width, on a card as in a table.
- **L1801** [web pages] The day something is recorded comes from the server's clock; no form asks for it.
