# The lessons that are this product's own: pet shop

Its specification, kept beside its build and in no other tree (L1701). One line per lesson, in the form `CLAUDE.md` describes.

- **L0005** [pet shop] The pet shop system is for staff: products and stock, customers and their pets, counter sales, grooming appointments. · prose: whether a feature is inside the scope is a reader's judgement
- **L0009** [pet shop] A sale beyond stock is refused whole, stock never goes below zero, and low stock is listed.
- **L0010** [pet shop] A sale records its method and the amount the server computed; it is never edited, only voided whole, once.
- **L0011** [pet shop] Grooming has one groomer and one-hour slots: an appointment belongs to a pet, and a taken slot is refused.
- **L0016** [pet shop] Voiding a sale asks first, on a second page that shows the sale; no page voids on one click.
- **L0017** [pet shop] Customers and pets can be corrected, and nothing is removed.
- **L0020** [pet shop] Cancelling an appointment is one click on the list: no question page, and opening an address never cancels.
- **L0021** [pet shop] The sales page lists the latest 200 sales and says how many there are; appointments before today are on no page; `/export.json` holds everything.
- **L0025** [pet shop] The pet shop's prices include tax, and its inputs are refused outside the table of bounds in the lesson.
