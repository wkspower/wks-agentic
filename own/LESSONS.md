# The lessons that are this product's own: school library

Its specification, kept beside its build and in no other tree (L1701). One line per lesson, in the form `CLAUDE.md` describes.

- **L0027** [school library] The school library system is for library staff at one desk: a catalogue of titles and their numbered copies, borrowers, loans, returns, renewals and the overdue list. · prose: whether a feature is inside the scope is a reader's judgement
- **L0028** [school library] A loan is of one numbered copy to one borrower: a copy that is out, lost or withdrawn is refused, and so is a borrower who has left or holds 3 books as a pupil, 10 as staff.
- **L0029** [school library] The server sets every date: due 14 days after lending, renewed at most twice to 14 days from today, and overdue loans are listed by class.
- **L0030** [school library] Returning a book is one click on the list: no question page, opening an address never returns, and a loan is never edited or removed.
- **L0031** [school library] Titles and borrowers can be corrected and nothing is removed: a copy is marked lost or withdrawn and back, lost while it is out ends its loan that day as lost, a borrower who has left is marked so.
- **L0032** [school library] The catalogue and the borrowers are searched and show the first 200 matches, saying how many; loans out and overdue are shown in full, loans that ended (returned or lost) the latest 200; `/export.json` holds everything.
- **L0033** [school library] The school library's inputs are refused outside the table of bounds in the lesson.
- **L0036** [school library] Classes are compared without regard to capitals: "7b" and "7B" are one class on the overdue list and in search, shown under the spelling most of its borrowers have.
