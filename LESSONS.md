# The lessons that are not `always` in force

One line per lesson, in the form `CLAUDE.md` describes. No session reads this
file whole: a hook gives each session, at its start, the lines in force for
the product in `product/`, or with no product every label of practice and
its lines (L0041). `./check --lessons LABEL` prints the lines a label brings.

Two kinds of lesson are here (L1401). Under a product's name, the `label`
of its file in `surface/`, are that product's own: its specification, shown
to no other product. Under every other label is practice.

- **L0005** [pet shop] The pet shop system is for staff: products and stock, customers and their pets, counter sales, grooming appointments. · prose: whether a feature is inside the scope is a reader's judgement
- **L0006** [python stdlib and sqlite on localhost] The web app on localhost is the only way in, on Python's standard library and one SQLite file.
- **L0007** [local web server] A request from another site, or to another host name, is refused.
- **L0008** [money] Money is whole cents, and every input has a stated bound.
- **L0009** [pet shop] A sale beyond stock is refused whole, stock never goes below zero, and low stock is listed.
- **L0010** [pet shop] A sale records its method and the amount the server computed; it is never edited, only voided whole, once.
- **L0011** [pet shop] Grooming has one groomer and one-hour slots: an appointment belongs to a pet, and a taken slot is refused.
- **L0012** [web pages] What a person does in the forms is checked in a real browser, and a missing browser fails.
- **L0014** [web pages] Every example a form shows is a value that form accepts.
- **L0016** [pet shop] Voiding a sale asks first, on a second page that shows the sale; no page voids on one click.
- **L0017** [pet shop] Customers and pets can be corrected, and nothing is removed.
- **L0020** [pet shop] Cancelling an appointment is one click on the list: no question page, and opening an address never cancels.
- **L0021** [pet shop] The sales page lists the latest 200 sales and says how many there are; appointments before today are on no page; `/export.json` holds everything.
- **L0025** [pet shop] The pet shop's prices include tax, and its inputs are refused outside the table of bounds in the lesson.
- **L0026** [web pages] On a narrow screen a list is shown as stacked cards, not as a table: nothing scrolls sideways, is crushed or breaks in two, and each row's actions are in sight, from 320 px up with the longest names allowed.
- **L0027** [school library] The school library system is for library staff at one desk: a catalogue of titles and their numbered copies, borrowers, loans, returns, renewals and the overdue list. · prose: whether a feature is inside the scope is a reader's judgement
- **L0028** [school library] A loan is of one numbered copy to one borrower: a copy that is out, lost or withdrawn is refused, and so is a borrower who has left or holds 3 books as a pupil, 10 as staff.
- **L0029** [school library] The server sets every date: due 14 days after lending, renewed at most twice to 14 days from today, and overdue loans are listed by class.
- **L0030** [school library] Returning a book is one click on the list: no question page, opening an address never returns, and a loan is never edited or removed.
- **L0031** [school library] Titles and borrowers can be corrected and nothing is removed: a copy is marked lost or withdrawn and back, lost while it is out ends its loan that day as lost, a borrower who has left is marked so.
- **L0032** [school library] The catalogue and the borrowers are searched and show the first 200 matches, saying how many; loans out and overdue are shown in full, loans that ended (returned or lost) the latest 200; `/export.json` holds everything.
- **L0033** [school library] The school library's inputs are refused outside the table of bounds in the lesson.
- **L0035** [web pages] After a refusal, going back shows the form with what was typed, except a field that is scanned into, which comes back empty; the refusal page promises only what holds.
- **L0036** [school library] Classes are compared without regard to capitals: "7b" and "7B" are one class on the overdue list and in search, shown under the spelling most of its borrowers have.
- **L0042** [web pages] Where a list is a table it fits its box with ordinary names: no text of a row is under the column of buttons held in sight.
- **L1201** [school canteen] The canteen till is for canteen staff at one till: a menu, counter sales in cash or from a prepaid balance, accounts of pupils and staff with top-ups and pay-outs, and the day's totals. · prose: whether a feature is inside the scope is a reader's judgement
- **L1202** [school canteen] A canteen sale is of menu items at the menu's prices, paid whole in cash or whole from one account's balance: the server computes the total and the change, and a sold-out item, cash short of the total, or a balance short of it refuses the whole sale.
- **L1203** [school canteen] A canteen balance is what its records add up to: top-ups in cash, less pay-outs in cash and sales paid from it, never below zero, never topped up above 1,000.00, and no top-up or sale for an account that has left.
- **L1204** [school canteen] A canteen sale or top-up is never edited, only voided whole, once, on a second page that shows it: a sale paid from a balance returns its money, and a top-up is voided only while the balance still covers it.
- **L1205** [school canteen] The canteen's items and accounts are corrected and never removed: a sale keeps the names and prices of its moment, an item is marked sold out and back with one click, an account is marked as having left, and a card number belongs to one account.
- **L1206** [school canteen] The server sets every canteen date, and the page of a day adds up what happened that day: sales by method, items sold, top-ups, pay-outs, voids, and the cash expected in the drawer, which is cash sales plus top-ups less pay-outs less what was voided that day.
- **L1207** [school canteen] The canteen's sales page lists the latest 200 sales and an account's page its latest 200 sales and its latest 200 top-ups and pay-outs, each saying how many there are; accounts are searched by name, class or card and show the first 200 matches; the menu is shown whole; `/export.json` holds everything.
- **L1208** [school canteen] The canteen's prices include tax, and its inputs are refused outside the table of bounds in the lesson.
- **L1209** [local web server] A connection that is open and sends nothing holds nobody up: the next request is answered all the same.
- **L1301** [maintenance requests] The maintenance tracker is for the staff of one apartment building at one desk: places, requests and their history, the workers who take them, and the overdue list. · prose: whether a feature is inside the scope is a reader's judgement
- **L1302** [maintenance requests] A request is of one active place, an apartment or a common area, and says its category, priority, description, reporter and whether staff may enter; a second request for the place is taken, and the place's page shows its open ones above the form.
- **L1303** [maintenance requests] A request is open, in progress, done or cancelled; done and cancelled can be reopened; every change is kept with its day and its note, and none is removed.
- **L1304** [maintenance requests] Start, done, cancel and reopen are each one click on the list: no question page, and opening an address changes nothing.
- **L1305** [maintenance requests] The server sets every date: a request is due 1 day after it was reported when urgent, 7 when normal, 30 when low, and the overdue list shows open and in-progress requests past due, the most overdue first.
- **L1306** [maintenance requests] A request has at most one worker at a time, from the register of workers and contractors; the worker can be changed or taken off while the request is not closed, and an inactive worker is given nothing new.
- **L1307** [maintenance requests] A request's place, category, priority, description and reporter can be corrected and nothing is ever removed: a place or a worker is marked inactive and back, and no two places have one name.
- **L1308** [maintenance requests] Open and in-progress requests are listed in full, urgent first and then oldest; done and cancelled show the latest 200 and say how many; a search shows the first 200 matches and says how many; `/export.json` holds everything.
- **L1309** [maintenance requests] The maintenance tracker's inputs are refused outside the table of bounds in the lesson.
- **L1501** [web pages] What a person typed can be corrected, and nothing is ever removed.
- **L1502** [web pages] Every input has a stated bound, all of them in one table in the product's own lesson, and what is outside it is refused.
- **L1503** [web pages] A list that only grows shows its latest 200 and says how many there are; a search shows the first 200 matches and says how many; what is still open is shown in full; `/export.json` holds everything.
- **L1504** [web pages] Undoing a record of money asks first, on a second page that shows it; every other change of state is one click on the list, with no question page; and opening an address changes nothing.
- **L1505** [money] A sale is recorded with the amount the server computed and is never edited: it is voided whole, once, and stays on record.
- **L1609** [web pages] Where a cell of a list holds two things, they are read apart at every width, on a card as in a table.
- **L1601** [tool hire] The tool hire system is for the shop's staff at one desk, with no login and nothing a customer touches: a catalogue of tools and their numbered units, customers, hiring out and taking back, deposits and charges, the overdue list and the day's takings; no reservations, delivery, sales of consumables or servicing schedules. · prose: whether a feature is inside the scope is a reader's judgement
- **L1602** [tool hire] A hire is of one numbered unit to one customer: a unit that is out, in repair, lost or withdrawn is refused, and so is a customer who is barred or has 5 units out.
- **L1603** [tool hire] The deposit is taken when a tool goes out, in cash or by card; when it comes back the server charges the days kept, one at least, at the rate the hire was made with, and sets the charge against the deposit; returned damaged or lost, the whole deposit is kept and the unit goes to repair or is marked lost.
- **L1604** [tool hire] The server sets every date of a hire: due as many days after the day out as were asked for, and overdue from the day after that while it is out.
- **L1605** [tool hire] Voiding a hire gives back all the money it took, and a unit that was out with it is available again; a hire that had ended leaves its unit as it is.
- **L1606** [tool hire] The tool hire shop's prices include tax, and its inputs are refused outside the table of bounds in the lesson.
- **L1607** [tool hire] What is out is listed soonest due first and what is overdue most overdue first, both in full; ended hires the latest ended first; tools are searched by name or unit number and customers by name, company, phone or ID.
- **L1608** [tool hire] The page of a day adds up the money that moved that day, in cash and by card: deposits taken, what returns collected and gave back, and what voids gave back.
