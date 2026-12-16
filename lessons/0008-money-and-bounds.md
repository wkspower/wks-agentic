# L0008 — Money is whole cents, and every input has a stated bound

## Reason
Floating-point money drifts by a cent: 19.99 times 100 is 1998.9999999999998.
An amount is read from its text into a whole number of cents and stays one.
An input with no bound is accepted until it breaks something later: a price
of 10^30 was stored without complaint on 2026-11-18. So every input a
product takes has a bound, written down where the next builder will read it.

Which bounds is the product's own decision and does not travel with this
lesson. The pet shop's are L0025.

## Source
The wizardly-cerf run, 2026-11-18 (no upper bound on prices). The person,
run 001, 2026-11-19 (answers 6 and 13).
Split in two on the person's decision of 2026-11-19 (run 005): this half
holds for any product that handles money; the pet shop's numbers and "tax
included" went to L0025. Accepted by the person the same day, from a one-line summary given in another session; the person has not read this file.

Run 016, 2026-12-07, on a failing case: the case sent one sale of three
lines, and the tool hire shop's hire is of one unit (L1602, the person's
answer). Where a product's surface says a sale holds one line, each line is
now a sale of its own and the amounts are added by the case
(`caselib.sell`). For the tool hire shop the amount read is the expected
charge a hire records when it is made, days asked for times the rate. The
lesson's sentence is unchanged; the person has not seen the change.

## State
common
Accepted as common: the person, 2026-11-26, as card 6 of the steward's first queue (`rulings/2026-11-26-first-queue.md`). They saw one table row in the coordinating session that named the eight lessons of practice only as "cross-site refused, real browser, narrow lists as cards, whole cents, and so on", with "2 to 4 products each" as the evidence and the coordinating session's view "Yes"; they had not read this file. They said "6. ok".
- pet shop: no upper bound on prices in the wizardly-cerf run; the person's answers, run 001 (6 and 13)
- school canteen: the person's "Accepted" to this label, run 012; its case then failed there for want of a pet shop and was made general
- tool hire: the person's "Accepted" to this label, run 016; its case then failed there, sending three lines in one sale to a shop whose hire is of one unit, and was widened
- hall booking: the person's "Accepted" to this label, run 019; its case then failed there, a booking's how many being its hours from start to end and not a number typed with the sale, and `caselib.sell` was widened

## What would be a regression
A price kept as anything but integer cents, an amount that went through
floating point on its way in, or an input added with no bound stated in a
lesson of its product.

The case was the pet shop's until run 012, 2026-11-20, when the school
canteen chose `money` and the case failed on it for want of a pet shop: it
was made general (L0024). The form that takes a price, the sale that adds
prices up and where the cents are read come from the product's surface
("money"). "Every input has a stated bound" is checked for the pet shop by
the case of L0025 and for the canteen by the case of L1208.
