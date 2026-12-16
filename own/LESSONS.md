# The lessons that are this product's own: school canteen

Its specification, kept beside its build and in no other tree (L1701). One line per lesson, in the form `CLAUDE.md` describes.

- **L1201** [school canteen] The canteen till is for canteen staff at one till: a menu, counter sales in cash or from a prepaid balance, accounts of pupils and staff with top-ups and pay-outs, and the day's totals. · prose: whether a feature is inside the scope is a reader's judgement
- **L1202** [school canteen] A canteen sale is of menu items at the menu's prices, paid whole in cash or whole from one account's balance: the server computes the total and the change, and a sold-out item, cash short of the total, or a balance short of it refuses the whole sale.
- **L1203** [school canteen] A canteen balance is what its records add up to: top-ups in cash, less pay-outs in cash and sales paid from it, never below zero, never topped up above 1,000.00, and no top-up or sale for an account that has left.
- **L1204** [school canteen] A canteen sale or top-up is never edited, only voided whole, once, on a second page that shows it: a sale paid from a balance returns its money, and a top-up is voided only while the balance still covers it.
- **L1205** [school canteen] The canteen's items and accounts are corrected and never removed: a sale keeps the names and prices of its moment, an item is marked sold out and back with one click, an account is marked as having left, and a card number belongs to one account.
- **L1206** [school canteen] The server sets every canteen date, and the page of a day adds up what happened that day: sales by method, items sold, top-ups, pay-outs, voids, and the cash expected in the drawer, which is cash sales plus top-ups less pay-outs less what was voided that day.
- **L1207** [school canteen] The canteen's sales page lists the latest 200 sales and an account's page its latest 200 sales and its latest 200 top-ups and pay-outs, each saying how many there are; accounts are searched by name, class or card and show the first 200 matches; the menu is shown whole; `/export.json` holds everything.
- **L1208** [school canteen] The canteen's prices include tax, and its inputs are refused outside the table of bounds in the lesson.
