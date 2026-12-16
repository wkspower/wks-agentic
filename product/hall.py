#!/usr/bin/env python3
"""Room bookings for a community hall: the booking secretary's diary, on one desk.

    python3 product/hall.py [--db hall.db] [--port 8000] [--today YYYY-MM-DD] [--sample]

One program on Python's standard library and one SQLite file; the pages on
http://127.0.0.1:PORT/ are the only way in. What it must do is in own/LESSONS.md.
"""
import argparse
import datetime
import html
import json
import re
import sqlite3
import sys
import threading
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SLOTS = ["%02d:%02d" % divmod(minutes, 60) for minutes in range(8 * 60, 22 * 60 + 1, 30)]  # 08:00 to 22:00 on the half hour
AHEAD = 365      # days from today a room can be booked for
MOST_ROOMS = 50
SHOWN = 200      # rows of a list that only grows, and of a search
DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
MONEY = re.compile(r"\d{1,4}(\.\d{1,2})?")
PHONE = re.compile(r"[0-9 +()\-]{5,20}")
LOCK = threading.Lock()
SET = {"db": "hall.db", "today": None, "port": 8000}

SCHEMA = """
CREATE TABLE IF NOT EXISTS rooms (
  id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, capacity INTEGER NOT NULL,
  rate_cents INTEGER NOT NULL, withdrawn INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS bookings (
  id INTEGER PRIMARY KEY AUTOINCREMENT, room_id INTEGER NOT NULL REFERENCES rooms(id), day TEXT NOT NULL,
  starts TEXT NOT NULL, ends TEXT NOT NULL, hirer TEXT NOT NULL, phone TEXT NOT NULL, purpose TEXT NOT NULL,
  series INTEGER, charge_cents INTEGER NOT NULL, cancelled INTEGER NOT NULL DEFAULT 0, cancelled_on TEXT, made_on TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS payments (
  id INTEGER PRIMARY KEY AUTOINCREMENT, booking_id INTEGER NOT NULL REFERENCES bookings(id), amount_cents INTEGER NOT NULL,
  paid_on TEXT NOT NULL, voided INTEGER NOT NULL DEFAULT 0, voided_on TEXT);
"""


class Refused(Exception):
    """What was sent is not taken. `typed` says whether a form the person filled in is behind it."""

    def __init__(self, message, typed=True):
        super().__init__(message)
        self.typed = typed


def today():
    return SET["today"] or datetime.date.today()


def connect():
    conn = sqlite3.connect(SET["db"], timeout=10)
    conn.row_factory = sqlite3.Row
    conn.create_function("fold", 1, lambda text: text.casefold(), deterministic=True)
    return conn


def money(cents):
    return "%d.%02d" % divmod(cents, 100)


def esc(text):
    return html.escape(str(text))


# ---- what is typed, held to its bound (own/lessons/1902-the-bounds.md) ----

def words(form, name, what, least, most):
    text = form.get(name, "").strip()
    if not least <= len(text) <= most or any(ord(letter) < 32 for letter in text):
        raise Refused("%s is %s characters%s." % (what, "up to %d" % most if not least else "%d to %d" % (least, most),
                                                  "" if least else ", or empty"))
    return text


def whole(form, name, what, least, most):
    text = form.get(name, "").strip()
    if not re.fullmatch(r"\d{1,6}", text) or not least <= int(text) <= most:
        raise Refused("%s is a whole number from %d to %d." % (what, least, most))
    return int(text)


def cents(form, name):
    text = form.get(name, "").strip()
    if not MONEY.fullmatch(text):
        raise Refused("The hourly rate is an amount such as 12.50, from 0.00 to 1000.00, with at most two decimals.")
    units, _, decimals = text.partition(".")
    value = int(units) * 100 + int((decimals + "00")[:2])
    if value > 100000:
        raise Refused("The hourly rate is at most 1000.00.")
    return value


def a_day(text, what, first, last):
    text = text.strip()
    try:
        day = datetime.date.fromisoformat(text) if DAY.fullmatch(text) else None
    except ValueError:
        day = None
    if day is None:
        raise Refused("%s is written YYYY-MM-DD, such as %s, and is a real day." % (what, today().isoformat()))
    if not first <= day <= last:
        raise Refused("%s is from %s to %s." % (what, first.isoformat(), last.isoformat()))
    return day


def room_fields(form):
    return words(form, "name", "The room's name", 1, 60), whole(form, "capacity", "Capacity", 1, 1000), cents(form, "rate")


def hirer_fields(form):
    hirer = words(form, "hirer", "The hirer's name", 1, 60)
    phone = form.get("phone", "").strip()
    if not PHONE.fullmatch(phone) or not re.search(r"\d", phone):
        raise Refused("The phone is 5 to 20 characters: digits, spaces and + - ( ), a digit among them.")
    return hirer, phone, words(form, "purpose", "The purpose", 0, 200)


def times(form):
    start, end = form.get("start", "").strip(), form.get("end", "").strip()
    if start not in SLOTS[:-1] or end not in SLOTS[1:]:
        raise Refused("A booking starts and ends on the half hour, from 08:00 to 22:00: choose both times.")
    if end <= start:
        raise Refused("A booking ends after it starts: %s is not after %s." % (end, start))
    return start, end


def charge_for(rate_cents, start, end):
    minutes = (int(end[:2]) - int(start[:2])) * 60 + int(end[3:]) - int(start[3:])
    return (rate_cents * minutes + 30) // 60  # whole cents, half a cent rounded up


def the_room(conn, form, staying=None):
    text = form.get("room", "").strip()
    room = conn.execute("SELECT * FROM rooms WHERE id = ?", (int(text),)).fetchone() if re.fullmatch(r"\d{1,9}", text) else None
    if room is None:
        raise Refused("Choose a room.")
    if room["withdrawn"] and room["id"] != staying:
        raise Refused("%s is withdrawn from booking." % room["name"])
    return room


def clashes(conn, room_id, day, start, end, mine=None):
    return conn.execute("SELECT * FROM bookings WHERE room_id = ? AND day = ? AND cancelled = 0 AND id IS NOT ? "
                        "AND starts < ? AND ends > ? ORDER BY starts", (room_id, day, mine, end, start)).fetchall()


def standing(conn, booking_id):
    return conn.execute("SELECT * FROM payments WHERE booking_id = ? AND voided = 0", (booking_id,)).fetchone()


# ---- the changes ----

def add_room(conn, form):
    name, capacity, rate = room_fields(form)
    if conn.execute("SELECT COUNT(*) FROM rooms").fetchone()[0] >= MOST_ROOMS:
        raise Refused("The hall has %d rooms, and that is the most it can have. A room is never removed: "
                      "rename one that is no longer used." % MOST_ROOMS)
    conn.execute("INSERT INTO rooms (name, capacity, rate_cents) VALUES (?, ?, ?)", (name, capacity, rate))
    return "/rooms"


def edit_room(conn, ident, form):
    name, capacity, rate = room_fields(form)
    conn.execute("UPDATE rooms SET name = ?, capacity = ?, rate_cents = ? WHERE id = ?", (name, capacity, rate, ident))
    return "/rooms"


def withdraw_room(conn, ident, gone):
    room = conn.execute("SELECT * FROM rooms WHERE id = ?", (ident,)).fetchone()
    if bool(room["withdrawn"]) == gone:
        raise Refused("%s is already %s." % (room["name"], "withdrawn from booking" if gone else "open for booking"), typed=False)
    conn.execute("UPDATE rooms SET withdrawn = ? WHERE id = ?", (int(gone), ident))
    return None


def add_booking(conn, form):
    room = the_room(conn, form)
    first = a_day(form.get("day", ""), "The day of a booking", today(), today() + datetime.timedelta(days=AHEAD))
    start, end = times(form)
    hirer, phone, purpose = hirer_fields(form)
    weeks = whole(form, "weeks", "The number of weeks", 1, 52)
    days = [first + datetime.timedelta(days=7 * week) for week in range(weeks)]
    late = [day.isoformat() for day in days if day > today() + datetime.timedelta(days=AHEAD)]
    if late:
        raise Refused("Nothing was booked. A room is booked up to %d days ahead, and of these %d weeks %s past that: %s."
                      % (AHEAD, weeks, "this one is" if len(late) == 1 else "these are", ", ".join(late)))
    taken = [day.isoformat() for day in days if clashes(conn, room["id"], day.isoformat(), start, end)]
    if taken:
        raise Refused("Nothing was booked. %s is already booked between %s and %s on %s."
                      % (room["name"], start, end, ", ".join(taken)))
    charge, series = charge_for(room["rate_cents"], start, end), None
    for day in days:
        made = conn.execute(
            "INSERT INTO bookings (room_id, day, starts, ends, hirer, phone, purpose, series, charge_cents, made_on) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (room["id"], day.isoformat(), start, end, hirer, phone, purpose, series, charge, today().isoformat())).lastrowid
        if weeks > 1 and series is None:
            series = made
            conn.execute("UPDATE bookings SET series = ? WHERE id = ?", (series, made))
    return "/?day=" + first.isoformat()


def edit_booking(conn, ident, form):
    old = conn.execute("SELECT * FROM bookings WHERE id = ?", (ident,)).fetchone()
    room = the_room(conn, form, staying=old["room_id"])
    start, end = times(form)
    hirer, phone, purpose = hirer_fields(form)
    day, charge = form.get("day", "").strip(), old["charge_cents"]
    if (room["id"], day, start, end) != (old["room_id"], old["day"], old["starts"], old["ends"]):
        if standing(conn, ident):
            raise Refused("This booking is paid. Its room, day and time stay as they are while the payment stands: "
                          "void the payment first, on the Payments page.")
        day = a_day(day, "The day of a booking", today(), today() + datetime.timedelta(days=AHEAD)).isoformat()
        if not old["cancelled"] and clashes(conn, room["id"], day, start, end, mine=ident):
            raise Refused("%s is already booked between %s and %s on %s." % (room["name"], start, end, day))
        charge = charge_for(room["rate_cents"], start, end)
    conn.execute("UPDATE bookings SET room_id = ?, day = ?, starts = ?, ends = ?, hirer = ?, phone = ?, purpose = ?, charge_cents = ? "
                 "WHERE id = ?", (room["id"], day, start, end, hirer, phone, purpose, charge, ident))
    return "/?day=" + day


def cancel_booking(conn, ident):
    old = conn.execute("SELECT * FROM bookings WHERE id = ?", (ident,)).fetchone()
    if old["cancelled"]:
        raise Refused("This booking is already cancelled.", typed=False)
    if standing(conn, ident):
        raise Refused("This booking is paid. Void the payment first, on the Payments page; then it can be cancelled.", typed=False)
    conn.execute("UPDATE bookings SET cancelled = 1, cancelled_on = ? WHERE id = ?", (today().isoformat(), ident))
    return None


def restore_booking(conn, ident):
    old = conn.execute("SELECT * FROM bookings WHERE id = ?", (ident,)).fetchone()
    if not old["cancelled"]:
        raise Refused("This booking is not cancelled.", typed=False)
    if clashes(conn, old["room_id"], old["day"], old["starts"], old["ends"], mine=ident):
        raise Refused("The room has been booked by someone else between %s and %s on %s, so this booking stays cancelled."
                      % (old["starts"], old["ends"], old["day"]), typed=False)
    conn.execute("UPDATE bookings SET cancelled = 0, cancelled_on = NULL WHERE id = ?", (ident,))
    return None


def add_payment(conn, form):
    text = form.get("booking", "").strip()
    booking = conn.execute("SELECT * FROM bookings WHERE id = ?", (int(text),)).fetchone() if re.fullmatch(r"\d{1,9}", text) else None
    if booking is None:
        raise Refused("There is no such booking to pay for.", typed=False)
    if booking["cancelled"]:
        raise Refused("This booking is cancelled: there is nothing to pay.", typed=False)
    if booking["charge_cents"] == 0:
        raise Refused("This booking is free: there is nothing to pay.", typed=False)
    if standing(conn, booking["id"]):
        raise Refused("This booking is already paid.", typed=False)
    conn.execute("INSERT INTO payments (booking_id, amount_cents, paid_on) VALUES (?, ?, ?)",
                 (booking["id"], booking["charge_cents"], today().isoformat()))  # the amount is the server's, never the form's
    return None


def void_payment(conn, ident):
    if conn.execute("SELECT voided FROM payments WHERE id = ?", (ident,)).fetchone()["voided"]:
        raise Refused("This payment is already voided.", typed=False)
    conn.execute("UPDATE payments SET voided = 1, voided_on = ? WHERE id = ?", (today().isoformat(), ident))
    return "/payments"


POSTS = [  # (address, table whose row the number names, what is done)
    (r"/rooms", None, lambda conn, form: add_room(conn, form)),
    (r"/rooms/(\d+)/edit", "rooms", edit_room),
    (r"/rooms/(\d+)/withdraw", "rooms", lambda conn, ident, form: withdraw_room(conn, ident, True)),
    (r"/rooms/(\d+)/return", "rooms", lambda conn, ident, form: withdraw_room(conn, ident, False)),
    (r"/bookings", None, lambda conn, form: add_booking(conn, form)),
    (r"/bookings/(\d+)/edit", "bookings", edit_booking),
    (r"/bookings/(\d+)/cancel", "bookings", lambda conn, ident, form: cancel_booking(conn, ident)),
    (r"/bookings/(\d+)/restore", "bookings", lambda conn, ident, form: restore_booking(conn, ident)),
    (r"/payments", None, lambda conn, form: add_payment(conn, form)),
    (r"/payments/(\d+)/void", "payments", lambda conn, ident, form: void_payment(conn, ident)),
]


# ---- the pages ----

STYLE = """
*{box-sizing:border-box}
body{margin:0;font:15px/1.4 system-ui,sans-serif;color:#1c2430;background:#f4f5f7}
nav{background:#22364f;padding:8px 16px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}
nav b{color:#fff;margin-right:8px}
nav a{color:#d6e2f0;text-decoration:none;padding:2px 0}
nav a.here{color:#fff;border-bottom:2px solid #fff}
main{padding:12px 16px 40px;max-width:1200px;margin:0 auto}
h1{font-size:21px;margin:8px 0 10px}
h2{font-size:17px;margin:22px 0 8px}
p{margin:8px 0;overflow-wrap:break-word}
.note{color:#56616f}
.scroll{overflow-x:auto;background:#fff;border:1px solid #d5d9df;border-radius:6px}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top;padding:7px 8px;border-bottom:1px solid #e6e8ec}
th{font-size:13px;color:#56616f;white-space:nowrap;background:#fafbfc}
tbody tr:last-child td{border-bottom:0}
td{white-space:nowrap}
td.words{white-space:normal;min-width:150px;overflow-wrap:break-word}
td.num,th.num{text-align:right}
td .part{display:block}
td .small{color:#56616f;font-size:13px}
tr.off td:not(.acts){color:#7b8490}
td.acts form,td.acts a{display:inline-block;margin:0 4px 4px 0}
td.acts{white-space:normal;text-align:right}
button,a.btn{font:inherit;white-space:nowrap;padding:4px 10px;border:1px solid #22364f;border-radius:5px;background:#22364f;color:#fff;cursor:pointer;text-decoration:none;display:inline-block}
button.quiet,a.btn.quiet{background:#fff;color:#22364f}
td a{white-space:nowrap}
form.card{background:#fff;border:1px solid #d5d9df;border-radius:6px;padding:12px;max-width:560px;display:grid;gap:10px}
form.card label{display:grid;gap:3px;font-size:13px;color:#56616f;min-width:0}
form.card input,form.card select{font:inherit;color:#1c2430;padding:6px 8px;border:1px solid #9aa3ae;border-radius:5px;width:100%;max-width:100%;min-width:0}
form.card .pair{display:grid;grid-template-columns:1fr 1fr;gap:10px}
form.card button{justify-self:start}
.days{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0}
.shown{background:#fff;border:1px solid #d5d9df;border-radius:6px;padding:10px 12px;max-width:560px;overflow-wrap:break-word}
.shown span{display:block}
@media (min-width:701px){
 td.acts,th.acts{position:sticky;right:0;background:#fff;box-shadow:-1px 0 0 #e6e8ec}
 th.acts{background:#fafbfc}
}
@media (max-width:700px){
 .scroll{overflow-x:visible;background:none;border:0}
 table,tbody,tr,td{display:block}
 thead{display:none}
 tr{background:#fff;border:1px solid #d5d9df;border-radius:6px;margin:0 0 10px;padding:4px 0}
 td,td.num{border:0;padding:4px 10px;text-align:left;white-space:normal;overflow-wrap:break-word}
 td.num{white-space:nowrap}
 td[data-label]::before{content:attr(data-label);display:block;font-size:12px;color:#56616f}
 td.acts{text-align:left;padding-top:8px}
}
"""
NAV = [("Day", "/"), ("Book", "/book"), ("Upcoming", "/upcoming"), ("Past", "/past"), ("Search", "/search"),
       ("Rooms", "/rooms"), ("Payments", "/payments")]


def page(title, body, here=None):
    links = "".join('<a href="%s"%s>%s</a>' % (path, ' class="here"' if name == here else "", name) for name, path in NAV)
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            "<title>%s · Hall booking</title><style>%s</style></head><body><nav><b>Community hall</b>%s</nav>\n<main>\n<h1>%s</h1>\n%s\n</main></body></html>"
            % (esc(title), STYLE, links, esc(title), body))


def table(heads, rows):
    """A list: a table on a wide screen and stacked cards on a narrow one. heads are (name, class); a row is (attributes, cells)."""
    head = "".join('<th%s>%s</th>' % (' class="%s"' % kind if kind in ("num", "acts") else "", esc(name)) for name, kind in heads)
    body = []
    for attributes, cells in rows:
        tds = "".join('<td%s%s>%s</td>' % (' class="%s"' % kind if kind else "", ' data-label="%s"' % esc(name) if name else "", cell)
                      for (name, kind), cell in zip(heads, cells))
        body.append("<tr %s>%s</tr>" % (attributes, tds))
    return '<div class="scroll"><table><thead><tr>%s</tr></thead>\n<tbody>%s</tbody></table></div>' % (head, "\n".join(body))


def parts(*texts):
    """Two things in one cell, each on its own line and apart in the page as written."""
    return " ".join('<span class="part%s">%s</span>' % (" small" if spot else "", text) for spot, text in enumerate(texts) if text)


def button(action, text, kind, hidden=None, quiet=False):
    field = '<input type="hidden" name="%s" value="%s">' % hidden if hidden else ""
    return '<form method="post" action="%s" class="%s">%s<button type="submit"%s>%s</button></form>' % (
        action, kind, field, ' class="quiet"' if quiet else "", text)


BOOKINGS = ("SELECT b.*, r.name AS room, (SELECT COUNT(*) FROM payments p WHERE p.booking_id = b.id AND p.voided = 0) AS paid "
            "FROM bookings b JOIN rooms r ON r.id = b.room_id ")
BOOKING_HEADS = [("When", ""), ("Room", "words"), ("Hirer", "words"), ("Charge", "num"), ("State", ""), ("", "acts")]


def booking_rows(found):
    rows = []
    for b in found:
        if b["cancelled"]:
            state = parts("cancelled", esc(b["cancelled_on"]))
        else:
            state = "paid" if b["paid"] else "to pay" if b["charge_cents"] else "free"
        acts = ['<a class="edit" href="/bookings/%d/edit">Edit</a>' % b["id"]]
        if b["cancelled"]:
            acts.append(button("/bookings/%d/restore" % b["id"], "Restore", "restore", quiet=True))
        elif not b["paid"]:
            if b["charge_cents"]:
                acts.append(button("/payments", "Paid", "pay", hidden=("booking", b["id"])))
            acts.append(button("/bookings/%d/cancel" % b["id"], "Cancel", "cancel", quiet=True))
        rows.append(('id="booking-%d"%s' % (b["id"], ' class="off"' if b["cancelled"] else ""), [
            parts(esc(b["day"]), "%s–%s" % (b["starts"], b["ends"]), "weekly" if b["series"] else ""),
            esc(b["room"]), parts(esc(b["hirer"]), esc(b["phone"]), esc(b["purpose"])), money(b["charge_cents"]), state, " ".join(acts)]))
    return rows


def bookings_table(found):
    return table(BOOKING_HEADS, booking_rows(found))


def free_times(taken):
    """What a room has free in a day, from the (start, end) of its live bookings in order."""
    gaps, at = [], SLOTS[0]
    for start, end in taken:
        if start > at:
            gaps.append("%s–%s" % (at, start))
        at = max(at, end)
    if at < SLOTS[-1]:
        gaps.append("%s–%s" % (at, SLOTS[-1]))
    return "all day" if not taken else ", ".join(gaps) or "none"


def day_page(conn, query):
    text = query.get("day", "")
    day = a_day(text, "The day shown", datetime.date(2000, 1, 1), datetime.date(2099, 12, 31)) if text else today()
    iso, step = day.isoformat(), datetime.timedelta(days=1)
    found = conn.execute(BOOKINGS + "WHERE b.day = ? ORDER BY b.starts, b.ends, b.id", (iso,)).fetchall()
    links = []
    if day > datetime.date(2000, 1, 1):
        links.append('<a class="btn quiet" href="/?day=%s">← %s</a>' % ((day - step).isoformat(), (day - step).isoformat()))
    if day != today():
        links.append('<a class="btn quiet" href="/">Today</a>')
    if day < datetime.date(2099, 12, 31):
        links.append('<a class="btn quiet" href="/?day=%s">%s →</a>' % ((day + step).isoformat(), (day + step).isoformat()))
    body = ['<div class="days">%s</div>' % " ".join(links),
            '<form method="get" action="/" class="card"><label>Another day: YYYY-MM-DD, a real day, from 2000-01-01 to 2099-12-31'
            '<input name="day" placeholder="%s" maxlength="10" required></label><button type="submit">Show</button></form>' % today().isoformat(),
            "<h2>Bookings</h2>"]
    live = [b for b in found if not b["cancelled"]]
    body.append('<p class="note">%d booked on %s%s.</p>' % (len(live), iso, ", %d cancelled" % (len(found) - len(live)) if len(found) > len(live) else ""))
    if found:
        body.append(bookings_table(found))
    body.append("<h2>Free</h2>")
    if today() <= day <= today() + datetime.timedelta(days=AHEAD):
        body.append('<p><a class="btn" href="/book?day=%s">Book a room on %s</a></p>' % (iso, iso))
    rooms = conn.execute("SELECT * FROM rooms ORDER BY id").fetchall()
    if rooms:
        rows = []
        for room in rooms:
            taken = [(b["starts"], b["ends"]) for b in live if b["room_id"] == room["id"]]
            free = free_times(taken) if not room["withdrawn"] or taken else "withdrawn from booking"
            rows.append(('id="room-%d"' % room["id"], [esc(room["name"]), str(room["capacity"]), free]))
        body.append(table([("Room", "words"), ("Capacity", "num"), ("Free", "words")], rows))
    else:
        body.append('<p>The hall has no rooms yet. <a href="/rooms">Add the rooms</a> first.</p>')
    return page("Day %s, %s" % (iso, day.strftime("%A")), "\n".join(body), "Day")


def options(values, chosen, empty):
    return '<option value="">%s</option>' % empty + "".join(
        '<option value="%s"%s>%s</option>' % (esc(value), " selected" if str(value) == str(chosen) else "", esc(shown)) for value, shown in values)


def booking_form(conn, action, held, new):
    """The form that makes a booking, or corrects one: `held` is what it arrives holding."""
    rooms = conn.execute("SELECT * FROM rooms WHERE withdrawn = 0 OR id = ? ORDER BY id", (held.get("room") or 0,)).fetchall()
    offered = [(room["id"], "%s · %d people · %s an hour" % (room["name"], room["capacity"], money(room["rate_cents"]))) for room in rooms]
    fields = [
        '<label>Room<select name="room">%s</select></label>' % options(offered, held.get("room", ""), "Choose a room"),
        '<label>Day: YYYY-MM-DD, a real day, from today to %d days ahead<input name="day" value="%s"%s maxlength="10" required></label>'
        % (AHEAD, esc(held.get("day", "")), ' placeholder="%s"' % today().isoformat() if new else ""),
        '<div class="pair"><label>From<select name="start">%s</select></label><label>To<select name="end">%s</select></label></div>'
        % (options([(slot, slot) for slot in SLOTS[:-1]], held.get("start", ""), "Choose"),
           options([(slot, slot) for slot in SLOTS[1:]], held.get("end", ""), "Choose")),
        '<label>Hirer: 1 to 60 characters<input name="hirer" value="%s" maxlength="60" required></label>' % esc(held.get("hirer", "")),
        '<label>Phone: 5 to 20 characters: digits, spaces and + - ( ), a digit among them<input name="phone" value="%s" maxlength="20" required></label>' % esc(held.get("phone", "")),
        '<label>Purpose: up to 200 characters, may be empty<input name="purpose" value="%s" maxlength="200"></label>' % esc(held.get("purpose", "")),
    ]
    if new:
        fields.append('<label>Weeks, the same time each week, each a booking of its own: a whole number, 1 to 52; every week within the %d days'
                      '<input name="weeks" value="1" inputmode="numeric" maxlength="2" required></label>' % AHEAD)
    return '<form method="post" action="%s" class="card book">%s<button type="submit">%s</button></form>' % (
        action, "\n".join(fields), "Book" if new else "Save")


def book_page(conn, query):
    if not conn.execute("SELECT COUNT(*) FROM rooms WHERE withdrawn = 0").fetchone()[0]:
        return page("Book a room", '<p>No room can be booked yet. <a href="/rooms">Add a room</a> first.</p>', "Book")
    note = '<p class="note">Open from 08:00 to 22:00. If the room is taken at that time, on any of the weeks, nothing is booked and the days are named.</p>'
    held = {"day": query["day"]} if DAY.fullmatch(query.get("day", "")) else {}
    return page("Book a room", note + booking_form(conn, "/bookings", held, True), "Book")


def booking_edit_page(conn, ident):
    b = conn.execute(BOOKINGS + "WHERE b.id = ?", (ident,)).fetchone()
    held = {"room": b["room_id"], "day": b["day"], "start": b["starts"], "end": b["ends"],
            "hirer": b["hirer"], "phone": b["phone"], "purpose": b["purpose"]}
    notes = []
    if b["paid"]:
        notes.append("This booking is paid: its room, day and time stay as they are while the payment stands. The hirer, phone and purpose can be corrected.")
    if b["cancelled"]:
        notes.append("This booking was cancelled on %s." % esc(b["cancelled_on"]))
    if b["series"]:
        notes.append("One week of a weekly booking: a correction here changes this week only.")
    notes.append("Charge %s, set again when the room, day or time is corrected." % money(b["charge_cents"]))
    body = "".join('<p class="note">%s</p>' % note for note in notes) + booking_form(conn, "/bookings/%d/edit" % ident, held, False)
    return page("Correct booking %d" % ident, body)


def counted_list(conn, where, args, order, what, kept):
    """A list of bookings that only grows, or a search: its first 200 in this order, and how many there are."""
    count = conn.execute("SELECT COUNT(*) FROM bookings b JOIN rooms r ON r.id = b.room_id " + where, args).fetchone()[0]
    found = conn.execute(BOOKINGS + where + order + " LIMIT %d" % SHOWN, args).fetchall()
    what = what[count == 1]
    said = "%d %s." % (count, what) if count <= SHOWN else "%d %s; the %s %d are shown. /export.json holds them all." % (count, what, kept, SHOWN)
    return '<p class="note">%s</p>' % said + (bookings_table(found) if found else "")


def upcoming_page(conn, query):
    found = conn.execute(BOOKINGS + "WHERE b.cancelled = 0 AND b.day >= ? ORDER BY b.day, b.starts, b.ends, b.id", (today().isoformat(),)).fetchall()
    body = '<p class="note">%d booked from today, %s, on. All are shown.</p>' % (len(found), today().isoformat())
    return page("Upcoming bookings", body + (bookings_table(found) if found else ""), "Upcoming")


def past_page(conn, query):
    body = counted_list(conn, "WHERE b.cancelled = 1 OR b.day < ?", (today().isoformat(),),
                        " ORDER BY b.day DESC, b.starts DESC, b.id DESC", ("bookings past or cancelled", "booking past or cancelled"), "latest")
    return page("Past and cancelled bookings", body, "Past")


def search_page(conn, query):
    form = ('<form method="get" action="/search" class="card"><label>Any part of the hirer\'s name: 1 to 60 characters'
            '<input name="q" value="%s" placeholder="Souza" maxlength="60" required></label><button type="submit">Search</button></form>')
    if "q" not in query or not query["q"].strip():
        return page("Search by hirer", form % "", "Search")
    q = words(query, "q", "What is searched for", 1, 60)
    body = counted_list(conn, "WHERE instr(fold(b.hirer), ?) > 0", (q.casefold(),), " ORDER BY b.day, b.starts, b.id",
                        ("bookings match “%s”" % esc(q), "booking matches “%s”" % esc(q)), "first")
    return page("Search by hirer", form % esc(q) + body, "Search")


ROOM_FIELDS = ('<label>Name: 1 to 60 characters<input name="name" value="%s"%s maxlength="60" required></label>'
               '<label>Capacity, people: a whole number, 1 to 1000<input name="capacity" value="%s"%s inputmode="numeric" maxlength="4" required></label>'
               '<label>Hourly rate: 0.00 to 1000.00, at most two decimals, no sign<input name="rate" value="%s"%s inputmode="decimal" maxlength="7" required></label>')


def rooms_page(conn, query):
    rows = []
    for room in conn.execute("SELECT * FROM rooms ORDER BY id").fetchall():
        acts = '<a class="edit" href="/rooms/%d/edit">Edit</a> ' % room["id"] + (
            button("/rooms/%d/return" % room["id"], "Return", "return", quiet=True) if room["withdrawn"]
            else button("/rooms/%d/withdraw" % room["id"], "Withdraw", "withdraw", quiet=True))
        rows.append(('id="room-%d"%s' % (room["id"], ' class="off"' if room["withdrawn"] else ""),
                     [esc(room["name"]), str(room["capacity"]), money(room["rate_cents"]),
                      "withdrawn" if room["withdrawn"] else "open", acts]))
    body = '<p class="note">%d of at most %d rooms. A room is never removed: it is withdrawn from booking, and keeps the bookings it has.</p>' % (len(rows), MOST_ROOMS)
    if rows:
        body += table([("Room", "words"), ("Capacity", "num"), ("Rate an hour", "num"), ("State", ""), ("", "acts")], rows)
    body += '<h2>Add a room</h2><form method="post" action="/rooms" class="card add">%s<button type="submit">Add</button></form>' % (
        ROOM_FIELDS % ("", ' placeholder="Main Hall"', "", ' placeholder="120"', "", ' placeholder="12.50 or 8"'))
    return page("Rooms", body, "Rooms")


def room_edit_page(conn, ident):
    room = conn.execute("SELECT * FROM rooms WHERE id = ?", (ident,)).fetchone()
    body = ('<p class="note">A new rate is for bookings made from now on: a booking keeps the charge it was made with.</p>'
            '<form method="post" action="/rooms/%d/edit" class="card room">%s<button type="submit">Save</button></form>'
            % (ident, ROOM_FIELDS % (esc(room["name"]), "", room["capacity"], "", money(room["rate_cents"]), "")))
    return page("Correct room %d" % ident, body)


PAYMENTS = ("SELECT p.*, b.day, b.starts, b.ends, b.hirer, b.phone, r.name AS room FROM payments p "
            "JOIN bookings b ON b.id = p.booking_id JOIN rooms r ON r.id = b.room_id ")


def payments_page(conn, query):
    count, total = conn.execute("SELECT COUNT(*), COALESCE(SUM(CASE WHEN voided = 0 THEN amount_cents END), 0) FROM payments").fetchone()
    found = conn.execute(PAYMENTS + "ORDER BY p.id DESC LIMIT %d" % SHOWN).fetchall()
    said = "%d payment%s recorded" % (count, "" if count == 1 else "s") + ("; the latest %d are shown. /export.json holds them all." % SHOWN if count > SHOWN else ".")
    body = '<p class="note">%s Standing, the voided ones left out: %s.</p>' % (said, money(total))
    rows = []
    for p in found:
        rows.append(('id="payment-%d"%s' % (p["id"], ' class="off"' if p["voided"] else ""), [
            parts(esc(p["paid_on"]), "payment %d" % p["id"]),
            parts(esc(p["room"]), esc(p["day"]), "%s–%s" % (p["starts"], p["ends"])), esc(p["hirer"]), money(p["amount_cents"]),
            parts("voided", esc(p["voided_on"])) if p["voided"] else "standing",
            "" if p["voided"] else '<a class="void" href="/payments/%d/void">Void</a>' % p["id"]]))
    if rows:
        body += table([("Paid on", ""), ("Booking", "words"), ("Hirer", "words"), ("Amount", "num"), ("State", ""), ("", "acts")], rows)
    return page("Payments", body, "Payments")


def void_page(conn, ident):
    p = conn.execute(PAYMENTS + "WHERE p.id = ?", (ident,)).fetchone()
    shown = ('<div class="shown"><span>Payment %d of <b>%s</b>, recorded on %s</span><span>%s, %s</span><span>%s on %s, %s–%s</span></div>'
             % (p["id"], money(p["amount_cents"]), esc(p["paid_on"]), esc(p["hirer"]), esc(p["phone"]), esc(p["room"]), esc(p["day"]), p["starts"], p["ends"]))
    if p["voided"]:
        return page("Void this payment?", shown + '<p>This payment was voided on %s. <a href="/payments">Back to the payments</a></p>' % esc(p["voided_on"]))
    body = (shown + '<p>A void is recorded with today\'s day and is not undone; the payment stays on record, marked as voided. '
            'The booking can then be corrected, cancelled or paid again.</p>'
            '<form method="post" action="/payments/%d/void" class="card void"><button type="submit">Void the payment</button></form>'
            '<p><a href="/payments">No, back to the payments</a></p>' % ident)
    return page("Void this payment?", body)


def export(conn):
    def rows(sql, flags):
        return [{key: bool(row[key]) if key in flags else row[key] for key in row.keys()} for row in conn.execute(sql)]
    return {"today": today().isoformat(),
            "rooms": rows("SELECT id, name, capacity, rate_cents, withdrawn FROM rooms ORDER BY id", ("withdrawn",)),
            "bookings": rows("SELECT id, room_id, day, starts AS start, ends AS end, hirer, phone, purpose, series, charge_cents, "
                             "cancelled, cancelled_on, made_on FROM bookings ORDER BY id", ("cancelled",)),
            "payments": rows("SELECT id, booking_id, amount_cents, paid_on, voided, voided_on FROM payments ORDER BY id", ("voided",))}


GETS = [(r"/", day_page), (r"/book", book_page), (r"/upcoming", upcoming_page), (r"/past", past_page),
        (r"/search", search_page), (r"/rooms", rooms_page), (r"/payments", payments_page)]
GETS_OF_A_ROW = [(r"/bookings/(\d+)/edit", "bookings", booking_edit_page), (r"/rooms/(\d+)/edit", "rooms", room_edit_page),
                 (r"/payments/(\d+)/void", "payments", void_page)]


def exists(conn, table, ident):
    return conn.execute("SELECT 1 FROM %s WHERE id = ?" % table, (int(ident),)).fetchone() is not None


class Handler(BaseHTTPRequestHandler):
    server_version = "Hall"

    def log_message(self, *args):
        pass

    def answer(self, status, body, kind="text/html; charset=utf-8", location=None):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'")
        if location:
            self.send_header("Location", location)
        self.end_headers()
        self.wfile.write(data)

    def plain(self, status, title, words_said):
        self.answer(status, page(title, "<p>%s</p>" % esc(words_said)))

    def ours(self):
        """A request from this machine's own pages, to this machine's own name (L0007)."""
        mine = ("127.0.0.1:%d" % SET["port"], "localhost:%d" % SET["port"])
        if self.headers.get("Host") not in mine:
            return False
        origin = self.headers.get("Origin")
        if origin is not None and origin not in ["http://" + name for name in mine]:
            return False
        return self.headers.get("Sec-Fetch-Site", "same-origin") in ("same-origin", "none")

    def do_GET(self):
        if not self.ours():
            return self.plain(403, "Refused", "This address answers only its own pages on this machine.")
        url = urllib.parse.urlsplit(self.path)
        query = {name: values[-1] for name, values in urllib.parse.parse_qs(url.query, keep_blank_values=True).items()}
        conn = connect()
        try:
            if url.path == "/export.json":
                return self.answer(200, json.dumps(export(conn), indent=1), "application/json; charset=utf-8")
            for pattern, make in GETS:
                if re.fullmatch(pattern, url.path):
                    return self.answer(200, make(conn, query))
            for pattern, table_name, make in GETS_OF_A_ROW:
                found = re.fullmatch(pattern, url.path)
                if found and exists(conn, table_name, found.group(1)):
                    return self.answer(200, make(conn, int(found.group(1))))
            if any(re.fullmatch(pattern, url.path) for pattern, _, _ in POSTS):
                return self.plain(405, "Nothing was changed", "This address takes a change from a button on a list; opening it changes nothing.")
            self.plain(404, "No such page", "There is no page at this address.")
        except Refused as refused:
            self.answer(400, page("Not accepted", '<p>%s</p><p>Go back and correct it.</p>' % esc(refused)))
        finally:
            conn.close()

    def do_POST(self):
        if not self.ours():
            return self.plain(403, "Refused", "This address answers only its own pages on this machine.")
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = -1
        if not 0 <= length <= 65536:
            return self.plain(413, "Too much", "That is more than a form of this hall holds.")
        sent = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8", "replace"), keep_blank_values=True)
        form = {name: values[-1] for name, values in sent.items()}
        path = urllib.parse.urlsplit(self.path).path
        with LOCK:
            conn = connect()
            try:
                for pattern, table_name, act in POSTS:
                    found = re.fullmatch(pattern, path)
                    if not found:
                        continue
                    if table_name and not exists(conn, table_name, found.group(1)):
                        break
                    try:
                        with conn:
                            where = act(conn, int(found.group(1)), form) if table_name else act(conn, form)
                    except Refused as refused:
                        back = ("Go back to the form: what you typed is still there, to be corrected." if refused.typed
                                else "Nothing was changed. Go back to the list.")
                        return self.answer(400, page("Not accepted", "<p>%s</p><p>%s</p>" % (esc(refused), back)))
                    return self.answer(303, "", location=where or self.came_from())
                self.plain(404, "No such page", "Nothing takes a change at this address.")
            finally:
                conn.close()

    def came_from(self):
        """The list the button was on, so that a click leaves the person where they were."""
        url = urllib.parse.urlsplit(self.headers.get("Referer") or "")
        if url.netloc == self.headers.get("Host") and url.path.startswith("/") and not url.path.startswith("//"):
            return url.path + ("?" + url.query if url.query else "")
        return "/upcoming"


def sample(conn):
    """A hall to look at: three rooms, a week of bookings around today, a weekly class, a payment and a cancellation."""
    if conn.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]:
        return
    day = lambda n: (today() + datetime.timedelta(days=n)).isoformat()
    conn.executemany("INSERT INTO rooms (name, capacity, rate_cents) VALUES (?, ?, ?)",
                     [("Main Hall", 120, 2500), ("Meeting Room", 12, 800), ("Kitchen", 6, 550)])
    made = [(1, -9, "18:00", "19:30", "Ana Souza", "555 0134", "Yoga class", 1), (1, -2, "18:00", "19:30", "Ana Souza", "555 0134", "Yoga class", 1),
            (1, 5, "18:00", "19:30", "Ana Souza", "555 0134", "Yoga class", 1), (1, 12, "18:00", "19:30", "Ana Souza", "555 0134", "Yoga class", 1),
            (2, 0, "10:00", "11:30", "Parish Council", "555 0101", "Monthly meeting", None), (1, 0, "14:00", "17:00", "Li Wei", "+55 (11) 5550-0177", "Birthday party", None),
            (3, 0, "13:30", "17:30", "Li Wei", "+55 (11) 5550-0177", "", None), (2, 1, "09:00", "10:00", "Bruno Lima", "555 0199", "Residents' association", None),
            (1, 3, "08:00", "22:00", "Village Fair Committee", "555 0150", "Christmas fair", None), (2, 2, "19:00", "21:00", "Carla Dias", "555 0188", "Book club", None)]
    rates = {1: 2500, 2: 800, 3: 550}
    for room, n, start, end, hirer, phone, purpose, series in made:
        conn.execute("INSERT INTO bookings (room_id, day, starts, ends, hirer, phone, purpose, series, charge_cents, made_on) VALUES (?,?,?,?,?,?,?,?,?,?)",
                     (room, day(n), start, end, hirer, phone, purpose, series, charge_for(rates[room], start, end), day(min(n, 0) - 14)))
    conn.execute("UPDATE bookings SET cancelled = 1, cancelled_on = ? WHERE id = 10", (day(0),))
    conn.executemany("INSERT INTO payments (booking_id, amount_cents, paid_on) VALUES (?, ?, ?)",
                     [(1, 3750, day(-9)), (2, 3750, day(-2)), (6, 7500, day(-1))])


def main():
    parser = argparse.ArgumentParser(description="Room bookings for a community hall, on this machine only.")
    parser.add_argument("--db", default="hall.db", help="the SQLite file everything is kept in (default: hall.db, where this is started)")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--today", help="run as if today were this day, YYYY-MM-DD")
    parser.add_argument("--sample", action="store_true", help="fill an empty file with a small hall to look at")
    args = parser.parse_args()
    SET["db"], SET["port"] = args.db, args.port
    if args.today:
        try:
            SET["today"] = datetime.date.fromisoformat(args.today)
        except ValueError:
            sys.exit("--today is written YYYY-MM-DD")
    conn = connect()
    with conn:
        conn.executescript(SCHEMA)
        if args.sample:
            sample(conn)
    conn.close()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.daemon_threads = True
    print("Hall booking on http://127.0.0.1:%d/ , kept in %s" % (args.port, args.db), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
