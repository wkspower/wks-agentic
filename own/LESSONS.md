# The lessons that are this product's own: maintenance requests

Its specification, kept beside its build and in no other tree (L1701). One line per lesson, in the form `CLAUDE.md` describes.

- **L1301** [maintenance requests] The maintenance tracker is for the staff of one apartment building at one desk: places, requests and their history, the workers who take them, and the overdue list. · prose: whether a feature is inside the scope is a reader's judgement
- **L1302** [maintenance requests] A request is of one active place, an apartment or a common area, and says its category, priority, description, reporter and whether staff may enter; a second request for the place is taken, and the place's page shows its open ones above the form.
- **L1303** [maintenance requests] A request is open, in progress, done or cancelled; done and cancelled can be reopened; every change is kept with its day and its note, and none is removed.
- **L1304** [maintenance requests] Start, done, cancel and reopen are each one click on the list: no question page, and opening an address changes nothing.
- **L1305** [maintenance requests] The server sets every date: a request is due 1 day after it was reported when urgent, 7 when normal, 30 when low, and the overdue list shows open and in-progress requests past due, the most overdue first.
- **L1306** [maintenance requests] A request has at most one worker at a time, from the register of workers and contractors; the worker can be changed or taken off while the request is not closed, and an inactive worker is given nothing new.
- **L1307** [maintenance requests] A request's place, category, priority, description and reporter can be corrected and nothing is ever removed: a place or a worker is marked inactive and back, and no two places have one name.
- **L1308** [maintenance requests] Open and in-progress requests are listed in full, urgent first and then oldest; done and cancelled show the latest 200 and say how many; a search shows the first 200 matches and says how many; `/export.json` holds everything.
- **L1309** [maintenance requests] The maintenance tracker's inputs are refused outside the table of bounds in the lesson.
