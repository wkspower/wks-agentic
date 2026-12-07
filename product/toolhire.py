#!/usr/bin/env python3
"""Tool hire: the desk of a tool hire shop, for its staff, on this machine only.

    python3 product/toolhire.py [--db toolhire.db] [--port 8000] [--today YYYY-MM-DD] [--sample]

Python's standard library and one SQLite file. What it must do is in the
lessons labelled `tool hire` and in the practice its labels bring.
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

SHOWN = 200          # a list that only grows shows its latest 200, a search its first 200
MOST_OUT = 5         # units one customer may have out at a time
METHODS = ("cash", "card")
LOCK = threading.Lock()
ARGS = None

SCHEMA = """
create table if not exists tools (id integer primary key, name text not null, rate_cents integer not null,
  deposit_cents integer not null);
create table if not exists units (id integer primary key, tool_id integer not null references tools(id),
  number text not null unique collate nocase, note text not null default '', state text not null default 'available');
create table if not exists customers (id integer primary key, name text not null, phone text not null,
  id_ref text not null, company text not null default '', barred integer not null default 0);
create table if not exists hires (id integer primary key, unit_id integer not null references units(id),
  customer_id integer not null references customers(id), method text not null, days integer not null,
  rate_cents integer not null, deposit_cents integer not null, quoted_cents integer not null,
  out_day text not null, due_day text not null, state text not null default 'out', end_day text,
  days_kept integer, charge_cents integer, kept_cents integer, collect_cents integer,
  voided integer not null default 0, voided_day text);
"""


class Refused(Exception):
    """What was sent is not taken. `typed` says whether a form with typed fields is behind it."""

    def __init__(self, text, typed=True, status=400):
        super().__init__(text)
        self.text, self.typed, self.status = text, typed, status


class Missing(Exception):
    pass


# ---- what a person types, and its bounds (the one table is in the lesson of bounds) ----

def text(form, name, what, least, most):
    value = " ".join(form.get(name, "").split())
    if not least <= len(value) <= most:
        if not value:
            raise Refused("%s is missing." % what)
        raise Refused("%s may hold %s%d characters; this has %d." % (what, "" if least < 2 else "%d to " % least, most, len(value)))
    return value


def phone(form):
    value = text(form, "phone", "The phone", 3, 30)
    if not re.fullmatch(r"[0-9 +()\-]+", value):
        raise Refused("The phone may hold digits, spaces and + - ( ) only.")
    return value


def unit_number(form, name="number"):
    value = text(form, name, "The unit number", 1, 12)
    if not re.fullmatch(r"[A-Za-z0-9]+", value):
        raise Refused("The unit number may hold letters and digits only.")
    return value


def cents(form, name, what, least, most):
    value = form.get(name, "").strip()
    if not re.fullmatch(r"\d{1,7}(\.\d{1,2})?", value):
        raise Refused("%s is an amount such as 12.50: digits, and at most two decimals after a point." % what)
    whole, _, part = value.partition(".")
    amount = int(whole) * 100 + int((part + "00")[:2])
    if not least <= amount <= most:
        raise Refused("%s is from %s to %s." % (what, money(least), money(most)))
    return amount


def whole(form, name, what, least, most):
    value = form.get(name, "").strip()
    if not re.fullmatch(r"\d{1,4}", value) or not least <= int(value) <= most:
        raise Refused("%s is a whole number from %d to %d." % (what, least, most))
    return int(value)


def search(query):
    value = " ".join(query.get("q", "").split())
    if len(value) > 100:
        raise Refused("The search text may hold 100 characters; this has %d." % len(value))
    return value


def like(value):
    return "%" + value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"


# ---- small things ----

def today():
    return ARGS.today or datetime.date.today().isoformat()


def day(value):
    return datetime.date.fromisoformat(value)


def money(amount):
    return "%s%d.%02d" % ("-" if amount < 0 else "", abs(amount) // 100, abs(amount) % 100)


def esc(value):
    return html.escape(str(value), quote=True)


def plural(count, one, many=None):
    return "%d %s" % (count, one if count == 1 else many or one + "s")


def connect():
    db = sqlite3.connect(ARGS.db)
    db.row_factory = sqlite3.Row
    db.execute("pragma foreign_keys = on")
    return db


def one(db, table, ident):
    row = db.execute("select * from %s where id = ?" % table, (ident,)).fetchone()
    if row is None:
        raise Missing()
    return row


# ---- pages ----

NAV = [("/", "Desk"), ("/hires", "Out"), ("/overdue", "Overdue"), ("/ended", "Ended"), ("/tools", "Tools"),
       ("/customers", "Customers"), ("/day", "Day")]

CSS = """
*{box-sizing:border-box}
body{margin:0;font:15px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;color:#1b2430;background:#f3f4f6}
nav{display:flex;flex-wrap:wrap;gap:.2rem .3rem;padding:.5rem .75rem;background:#22364f}
nav a{color:#fff;text-decoration:none;padding:.3rem .6rem;border-radius:4px;white-space:nowrap}
nav a.here{background:#3f6ea5}
main{max-width:1100px;margin:0 auto;padding:1rem;overflow-wrap:break-word}
h1{font-size:1.4rem;margin:.2rem 0 .8rem}h2{font-size:1.1rem;margin:1.4rem 0 .5rem}
a{color:#1d5fa8}
.scroll{overflow-x:auto;background:#fff;border:1px solid #d5d9e0;border-radius:6px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:.4rem .4rem;text-align:left;vertical-align:top;border-bottom:1px solid #e3e6eb}
th{background:#eef0f4;white-space:nowrap}
tbody tr:last-child td{border-bottom:0}
td{white-space:nowrap}
td.words{white-space:normal;min-width:150px;overflow-wrap:break-word}
td.num,th.num{text-align:right}
td.act,th.act{position:sticky;right:0;background:#fff;white-space:nowrap;border-left:1px solid #e3e6eb}
th.act{background:#eef0f4}
td span,td small{display:block}
td small{color:#566173;font-size:13px}
td form,p form{display:inline}
button,a.btn{font:inherit;font-size:14px;white-space:nowrap;padding:.3rem .65rem;border:1px solid #2c5d93;border-radius:4px;
 background:#2f6db0;color:#fff;cursor:pointer;text-decoration:none;display:inline-block}
button.quiet{background:#fff;color:#1d4f86}
button.warn{background:#fff;color:#9a2b1c;border-color:#9a2b1c}
form.card{background:#fff;border:1px solid #d5d9e0;border-radius:6px;padding:.8rem;margin:.6rem 0;max-width:34rem}
form.card label{display:block;margin:0 0 .6rem;font-weight:600}
form.card input,form.card select{display:block;width:100%;max-width:100%;font:inherit;padding:.4rem;margin-top:.15rem;
 border:1px solid #9aa3b0;border-radius:4px;font-weight:400;background:#fff}
form.card small{font-weight:400;color:#566173}
form.find{display:flex;gap:.4rem;max-width:34rem;margin:.6rem 0}
form.find input{flex:1;min-width:0;font:inherit;padding:.4rem;border:1px solid #9aa3b0;border-radius:4px}
.tag,td span.tag{display:inline-block;padding:0 .4rem;border-radius:3px;background:#e6e9ee;font-size:13px}
.late,.tag.bad{background:#f8dcd7;color:#8a2114}
.late{display:inline-block;padding:0 .3rem;border-radius:3px;font-size:13px}
.money{font-size:1.25rem;font-weight:700;background:#fff7d6;border:1px solid #e2cf7a;border-radius:6px;padding:.6rem .8rem;margin:.6rem 0}
.refusal{background:#f8dcd7;border:1px solid #d99a90;border-radius:6px;padding:.6rem .8rem;font-weight:600}
dl{display:grid;grid-template-columns:max-content 1fr;gap:.25rem 1rem;background:#fff;border:1px solid #d5d9e0;border-radius:6px;padding:.8rem;margin:.6rem 0}
dt{color:#566173}dd{margin:0;min-width:0}
.tiles{display:flex;flex-wrap:wrap;gap:.6rem;margin:.6rem 0}
.tiles a{flex:1 1 9rem;background:#fff;border:1px solid #d5d9e0;border-radius:6px;padding:.7rem;text-decoration:none;color:inherit}
.tiles b{display:block;font-size:1.6rem}
p.count{color:#566173;margin:.4rem 0}
@media (max-width:700px){
 thead{display:none}
 table,tbody,tr,td{display:block}
 .scroll{background:none;border:0;overflow-x:visible}
 tr{background:#fff;border:1px solid #d5d9e0;border-radius:6px;padding:.5rem .6rem;margin:0 0 .7rem}
 td,tbody tr:last-child td{border:0;padding:.15rem 0;white-space:normal;min-width:0;text-align:left}
 td.num{text-align:left}
 td::before{content:attr(data-label) ": ";font-weight:600;color:#566173}
 td.act{position:static;border:0;padding-top:.4rem}
 td.act::before{content:attr(data-label) " ";display:block}
 td span,td small,td span.tag{display:inline}
 td span.tag{margin-left:.3rem}
 dl{grid-template-columns:1fr}
}
"""


def page(title, body, status=200):
    links = "".join('<a href="%s"%s>%s</a>' % (path, ' class="here"' if name == title else "", name) for path, name in NAV)
    return status, ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
                    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
                    "<title>%s · Tool hire</title><style>%s</style></head><body><nav>%s</nav><main>%s</main></body></html>"
                    % (esc(title), CSS, links, body))


def table(heads, rows, none):
    """A list. heads: (name, class); rows: lists of html, one per head."""
    if not rows:
        return "<p>%s</p>" % none
    out = ['<div class="scroll"><table><thead><tr>']
    out += ['<th%s>%s</th>' % (' class="%s"' % cls if cls else "", name) for name, cls in heads]
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>" + "".join('<td%s data-label="%s">%s</td>' % (' class="%s"' % cls if cls else "", name, cell)
                                    for (name, cls), cell in zip(heads, row)) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def button(path, label, cls=""):
    return '<form method="post" action="%s"><button type="submit"%s>%s</button></form>' % (
        path, ' class="%s"' % cls if cls else "", label)


def field(label, name, value="", example="", hint="", kind="text"):
    return '<label>%s%s<input type="%s" name="%s" value="%s"%s></label>' % (
        label, " <small>%s</small>" % hint if hint else "", kind, name, esc(value),
        ' placeholder="%s"' % esc(example) if example else "")


HIRES = """select h.*, u.number, u.tool_id, t.name as tool, c.name as customer, c.company
 from hires h join units u on u.id = h.unit_id join tools t on t.id = u.tool_id join customers c on c.id = h.customer_id """
OUT = "h.state = 'out' and h.voided = 0"


def late(hire, now):
    """Days past due of a hire that is out, or 0."""
    return max(0, (day(now) - day(hire["due_day"])).days) if hire["state"] == "out" and not hire["voided"] else 0


def state_of(hire):
    return "voided" if hire["voided"] else {"out": "out", "returned": "returned", "damaged": "returned damaged",
                                             "lost": "lost"}[hire["state"]]


def out_rows(hires, now):
    heads = [("Hire", ""), ("Tool", "words"), ("Customer", "words"), ("Days", ""), ("Deposit", "num"), ("Action", "act")]
    rows = []
    for h in hires:
        over = late(h, now)
        rows.append(['<a href="/hires/%d">#%d</a>' % (h["id"], h["id"]),
                     "%s<small>unit %s</small>" % (esc(h["tool"]), esc(h["number"])),
                     esc(h["customer"]) + ("<small>%s</small>" % esc(h["company"]) if h["company"] else ""),
                     "<span>out %s</span><span>due %s</span>%s" % (h["out_day"], h["due_day"],
                                                                 '<span class="late">%d d late</span>' % over if over else ""),
                     money(h["deposit_cents"]),
                     button("/hires/%d/return" % h["id"], "Returned")])
    return heads, rows


def ended_rows(hires):
    heads = [("Hire", ""), ("Tool", "words"), ("Customer", "words"), ("Days", ""), ("Charge", "num"), ("Action", "act")]
    rows = []
    for h in hires:
        if h["state"] == "out":
            days = "<span>out %s</span><span>voided %s</span>" % (h["out_day"], h["voided_day"])
        else:
            days = "<span>out %s</span><span>back %s</span><span>%s kept</span>" % (h["out_day"], h["end_day"], plural(h["days_kept"], "day"))
        rows.append(['<a href="/hires/%d">#%d</a><span class="tag%s">%s</span>' % (
                         h["id"], h["id"], " bad" if h["voided"] or h["state"] in ("damaged", "lost") else "", state_of(h)),
                     "%s<small>unit %s</small>" % (esc(h["tool"]), esc(h["number"])),
                     esc(h["customer"]) + ("<small>%s</small>" % esc(h["company"]) if h["company"] else ""),
                     days, money(h["charge_cents"]) if h["charge_cents"] is not None else "–",
                     '<a class="btn" href="/hires/%d">Open</a>' % h["id"]])
    return heads, rows


def desk(db, query):
    now = today()
    out = db.execute("select count(*) from hires h where " + OUT).fetchone()[0]
    over = db.execute("select count(*) from hires h where %s and h.due_day < ?" % OUT, (now,)).fetchone()[0]
    free = db.execute("select count(*) from units where state = 'available'").fetchone()[0]
    repair = db.execute("select count(*) from units where state = 'repair'").fetchone()[0]
    body = ("<h1>Desk</h1><p>Today is %s.</p><div class=\"tiles\">"
            '<a href="/hires"><b>%d</b>out on hire</a><a href="/overdue"><b>%d</b>overdue</a>'
            '<a href="/tools"><b>%d</b>units available</a><a href="/tools"><b>%d</b>in repair</a></div>'
            "<h2>Hire out or take back</h2><p>Find the customer; the hire form is on the customer's page. "
            "Tools that come back are on <a href=\"/hires\">Out</a>.</p>"
            '<form class="find" method="get" action="/customers"><input name="q" aria-label="Find a customer" placeholder="Lima">'
            '<button type="submit">Find customer</button></form>'
            '<form class="find" method="get" action="/tools"><input name="q" aria-label="Find a tool" placeholder="mixer">'
            '<button type="submit">Find tool</button></form>') % (now, out, over, free, repair)
    return page("Desk", body)


def hires_out(db, query):
    now = today()
    hires = db.execute(HIRES + "where " + OUT + " order by h.due_day, h.id").fetchall()
    heads, rows = out_rows(hires, now)
    return page("Out", "<h1>Out on hire</h1><p class=\"count\">%s out, shown in full, the soonest due first.</p>%s"
                % (plural(len(hires), "hire"), table(heads, rows, "Nothing is out.")))


def overdue(db, query):
    now = today()
    hires = db.execute(HIRES + "where " + OUT + " and h.due_day < ? order by h.due_day, h.id", (now,)).fetchall()
    heads, rows = out_rows(hires, now)
    return page("Overdue", "<h1>Overdue</h1><p class=\"count\">%s overdue on %s, the most overdue first.</p>%s"
                % (plural(len(hires), "hire"), now, table(heads, rows, "Nothing is overdue.")))


ENDED = "(h.state != 'out' or h.voided = 1)"
LATEST = " order by coalesce(h.end_day, h.voided_day) desc, h.id desc limit %d" % SHOWN


def ended(db, query):
    count = db.execute("select count(*) from hires h where " + ENDED).fetchone()[0]
    hires = db.execute(HIRES + "where " + ENDED + LATEST).fetchall()
    heads, rows = ended_rows(hires)
    return page("Ended", "<h1>Ended hires</h1><p class=\"count\">%s%s.</p>%s" % (
        plural(count, "ended hire"), ", the latest %d shown" % SHOWN if count > SHOWN else "",
        table(heads, rows, "No hire has ended yet.")))


def tools(db, query):
    q = search(query)
    where, args = "", ()
    if q:
        where = "where t.name like ? escape '\\' or exists (select 1 from units u where u.tool_id = t.id and u.number like ? escape '\\')"
        args = (like(q), like(q))
    count = db.execute("select count(*) from tools t " + where, args).fetchone()[0]
    found = db.execute("select t.*, (select count(*) from units u where u.tool_id = t.id and u.state = 'available') as free, "
                       "(select count(*) from units u where u.tool_id = t.id) as units from tools t %s order by t.name collate nocase, t.id limit %d"
                       % (where, SHOWN), args).fetchall()
    heads = [("Tool", "words"), ("Rate a day", "num"), ("Deposit", "num"), ("Units", ""), ("Action", "act")]
    rows = [[esc(t["name"]), money(t["rate_cents"]), money(t["deposit_cents"]), "%d of %d available" % (t["free"], t["units"]),
             '<a class="btn" href="/tools/%d">Open</a>' % t["id"]] for t in found]
    said = "%s%s." % (plural(count, "matching tool" if q else "tool"), ", the first %d shown" % SHOWN if count > SHOWN else "")
    body = ("<h1>Tools</h1>"
            '<form class="find" method="get" action="/tools"><input name="q" value="%s" aria-label="Search tools" placeholder="mixer or 0042">'
            '<button type="submit">Search</button></form><p class="count">%s Searched by name or unit number.</p>%s'
            '<h2>New tool</h2><form class="card" method="post" action="/tools">%s%s%s<button type="submit">Add tool</button></form>'
            % (esc(q), said, table(heads, rows, "No tool matches." if q else "No tool yet."),
               field("Name", "name", example="Cement mixer 140 l"),
               field("Rate a day", "rate", example="18.50", hint="tax included"),
               field("Deposit", "deposit", example="50.00 or 0")))
    return page("Tools", body)


UNIT_STATES = {"available": "available", "out": "out on hire", "repair": "in repair", "lost": "lost", "withdrawn": "withdrawn"}
MOVES = {"repaired": (("repair",), "available", "Repaired", ""), "withdraw": (("available", "repair"), "withdrawn", "Withdraw", "quiet"),
         "restore": (("withdrawn",), "available", "Back in use", ""), "found": (("lost",), "available", "Found", "")}


def tool_page(db, query, ident):
    tool = one(db, "tools", ident)
    units = db.execute("select u.*, (select h.id from hires h where h.unit_id = u.id and h.state = 'out' and h.voided = 0) as hire "
                       "from units u where u.tool_id = ? order by u.number collate nocase", (ident,)).fetchall()
    heads = [("Unit", ""), ("State", ""), ("Note", "words"), ("Action", "act")]
    rows = []
    for u in units:
        acts = [button("/units/%d/%s" % (u["id"], move), label, cls) for move, (was, _, label, cls) in MOVES.items() if u["state"] in was]
        if u["hire"]:
            acts.append('<a class="btn" href="/hires/%d">Hire #%d</a>' % (u["hire"], u["hire"]))
        acts.append('<a href="/units/%d/edit">Edit</a>' % u["id"])
        rows.append([esc(u["number"]), '<span class="tag%s">%s</span>' % (" bad" if u["state"] in ("repair", "lost") else "", UNIT_STATES[u["state"]]),
                     esc(u["note"]) or "–", " ".join(acts)])
    body = ("<h1>%s</h1><dl><dt>Rate a day</dt><dd>%s, tax included</dd><dt>Deposit</dt><dd>%s</dd></dl>"
            '<p><a href="/tools/%d/edit">Correct this tool</a></p><h2>Units</h2><p class="count">%s.</p>%s'
            '<h2>New unit</h2><form class="card" method="post" action="/units"><input type="hidden" name="tool_id" value="%d">%s%s'
            '<button type="submit">Add unit</button></form>'
            % (esc(tool["name"]), money(tool["rate_cents"]), money(tool["deposit_cents"]), tool["id"], plural(len(units), "unit"),
               table(heads, rows, "No unit yet: add each one with the number on its tag."), tool["id"],
               field("Unit number", "number", example="0042", hint="the number on the tool's tag, letters and digits"),
               field("Note", "note", hint="optional")))
    return page(tool["name"], body)


def tool_edit(db, query, ident):
    tool = one(db, "tools", ident)
    body = ('<h1>Correct a tool</h1><form class="card" method="post" action="/tools/%d/edit">%s%s%s<button type="submit">Save</button></form>'
            "<p>Hires already made keep the rate and deposit they were made with.</p>"
            % (tool["id"], field("Name", "name", tool["name"]), field("Rate a day", "rate", money(tool["rate_cents"]), hint="tax included"),
               field("Deposit", "deposit", money(tool["deposit_cents"]))))
    return page("Correct " + tool["name"], body)


def unit_edit(db, query, ident):
    unit = one(db, "units", ident)
    body = ('<h1>Correct a unit</h1><form class="card" method="post" action="/units/%d/edit">%s%s<button type="submit">Save</button></form>'
            % (unit["id"], field("Unit number", "number", unit["number"], hint="letters and digits"), field("Note", "note", unit["note"], hint="optional")))
    return page("Correct unit " + unit["number"], body)


def customers(db, query):
    q = search(query)
    where, args = "", ()
    if q:
        where = "where c.name like ? escape '\\' or c.company like ? escape '\\' or c.phone like ? escape '\\' or c.id_ref like ? escape '\\'"
        args = (like(q),) * 4
    count = db.execute("select count(*) from customers c " + where, args).fetchone()[0]
    found = db.execute("select c.*, (select count(*) from hires h where h.customer_id = c.id and %s) as out from customers c %s "
                       "order by c.name collate nocase, c.id limit %d" % (OUT, where, SHOWN), args).fetchall()
    heads = [("Customer", "words"), ("Company", "words"), ("Phone", ""), ("ID", "words"), ("Out", ""), ("Action", "act")]
    rows = [[esc(c["name"]) + ('<span class="tag bad">barred</span>' if c["barred"] else ""), esc(c["company"]) or "–",
             esc(c["phone"]), esc(c["id_ref"]), "%d out" % c["out"], '<a class="btn" href="/customers/%d">Open</a>' % c["id"]] for c in found]
    said = "%s%s." % (plural(count, "matching customer" if q else "customer"), ", the first %d shown" % SHOWN if count > SHOWN else "")
    body = ("<h1>Customers</h1>"
            '<form class="find" method="get" action="/customers"><input name="q" value="%s" aria-label="Search customers" placeholder="Lima or 555 0101">'
            '<button type="submit">Search</button></form><p class="count">%s Searched by name, company, phone or ID.</p>%s'
            '<h2>New customer</h2><form class="card" method="post" action="/customers">%s<button type="submit">Add customer</button></form>'
            % (esc(q), said, table(heads, rows, "No customer matches." if q else "No customer yet."), customer_fields()))
    return page("Customers", body)


def customer_fields(c=None):
    examples = c is None
    c = c or {"name": "", "phone": "", "id_ref": "", "company": ""}
    return (field("Name", "name", c["name"], "Ana Lima" if examples else "")
            + field("Phone", "phone", c["phone"], "555 0101 or +55 (11) 91234-5678" if examples else "")
            + field("ID shown", "id_ref", c["id_ref"], "Driving licence 12345678" if examples else "", hint="the document and its number")
            + field("Company", "company", c["company"], hint="optional"))


def customer_page(db, query, ident):
    c = one(db, "customers", ident)
    now = today()
    out = db.execute(HIRES + "where h.customer_id = ? and " + OUT + " order by h.due_day, h.id", (ident,)).fetchall()
    count = db.execute("select count(*) from hires h where h.customer_id = ? and " + ENDED, (ident,)).fetchone()[0]
    past = db.execute(HIRES + "where h.customer_id = ? and " + ENDED + LATEST, (ident,)).fetchall()
    heads, rows = out_rows(out, now)
    body = ["<h1>%s</h1>" % esc(c["name"]),
            "<dl><dt>Phone</dt><dd>%s</dd><dt>ID shown</dt><dd>%s</dd><dt>Company</dt><dd>%s</dd></dl>"
            % (esc(c["phone"]), esc(c["id_ref"]), esc(c["company"]) or "–"),
            '<p><a href="/customers/%d/edit">Correct this customer</a> ' % c["id"],
            button("/customers/%d/unbar" % c["id"], "Lift the bar", "quiet") if c["barred"]
            else button("/customers/%d/bar" % c["id"], "Bar", "warn"), "</p>",
            "<h2>Out now</h2><p class=\"count\">%s out of %d at most.</p>" % (plural(len(out), "unit"), MOST_OUT),
            table(heads, rows, "Nothing is out with this customer.")]
    if c["barred"]:
        body.append('<p class="refusal">This customer is barred and gets no new hire.</p>')
    else:
        body.append('<h2>Hire out</h2><form class="card" method="post" action="/hires"><input type="hidden" name="customer_id" value="%d">%s%s'
                    '<label>Deposit paid by<select name="method"><option value="">choose…</option><option value="cash">cash</option>'
                    '<option value="card">card</option></select></label><button type="submit">Hire out</button></form>'
                    % (c["id"], field("Unit number", "unit", hint="the number on the tool's tag"),
                       field("Days asked for", "days", example="3", hint="1 to 90; due that many days after today")))
    heads, rows = ended_rows(past)
    body.append("<h2>Earlier hires</h2><p class=\"count\">%s%s.</p>%s" % (
        plural(count, "ended hire"), ", the latest %d shown" % SHOWN if count > SHOWN else "",
        table(heads, rows, "None yet.")))
    return page(c["name"], "".join(body))


def customer_edit(db, query, ident):
    c = one(db, "customers", ident)
    body = ('<h1>Correct a customer</h1><form class="card" method="post" action="/customers/%d/edit">%s<button type="submit">Save</button></form>'
            % (c["id"], customer_fields(c)))
    return page("Correct " + c["name"], body)


def taken(hire):
    """Cents the shop holds from this hire: the deposit, and what the return collected or gave back."""
    return hire["deposit_cents"] + (hire["collect_cents"] or 0)


def hire_details(h, now):
    over = late(h, now)
    rows = [("Tool", '%s, unit %s (<a href="/tools/%d">open</a>)' % (esc(h["tool"]), esc(h["number"]), h["tool_id"])),
            ("Customer", '%s%s (<a href="/customers/%d">open</a>)' % (esc(h["customer"]), ", " + esc(h["company"]) if h["company"] else "", h["customer_id"])),
            ("State", "%s%s" % (state_of(h), ' <span class="late">%d d late</span>' % over if over else "")),
            ("Out", h["out_day"]), ("Due", "%s, after %s asked for" % (h["due_day"], plural(h["days"], "day"))),
            ("Rate a day", money(h["rate_cents"])), ("Expected charge", money(h["quoted_cents"])),
            ("Deposit", "%s, paid by %s" % (money(h["deposit_cents"]), h["method"]))]
    if h["state"] != "out":
        rows += [("Ended", "%s, %s kept" % (h["end_day"], plural(h["days_kept"], "day"))), ("Charge", money(h["charge_cents"])),
                 ("Deposit kept", money(h["kept_cents"]))]
    if h["voided"]:
        rows.append(("Voided", h["voided_day"]))
    return "<dl>%s</dl>" % "".join("<dt>%s</dt><dd>%s</dd>" % row for row in rows)


def hire_page(db, query, ident):
    h = db.execute(HIRES + "where h.id = ?", (ident,)).fetchone()
    if h is None:
        raise Missing()
    how = "in cash" if h["method"] == "cash" else "to the card"
    if h["voided"]:
        say = "Voided on %s: %s was given back %s." % (h["voided_day"], money(taken(h)), how)
    elif h["state"] == "out":
        say = "Deposit of %s taken %s." % (money(h["deposit_cents"]), "in cash" if h["method"] == "cash" else "by card")
    elif h["collect_cents"] >= 0:
        say = "Collect %s %s: the charge of %s%s." % (
            money(h["collect_cents"]), "in cash" if h["method"] == "cash" else "by card", money(h["charge_cents"]),
            ", and the deposit of %s is kept" % money(h["kept_cents"]) if h["kept_cents"] else ", less the deposit of %s" % money(h["deposit_cents"]))
    else:
        say = "Give back %s %s: the deposit of %s less the charge of %s." % (
            money(-h["collect_cents"]), how, money(h["deposit_cents"]), money(h["charge_cents"]))
    body = ["<h1>Hire #%d</h1><p class=\"money\">%s</p>%s" % (h["id"], say, hire_details(h, today()))]
    if not h["voided"]:
        body.append("<p>")
        if h["state"] == "out":
            body += [button("/hires/%d/return" % ident, "Returned"), " ", button("/hires/%d/damaged" % ident, "Returned damaged", "warn"),
                     " ", button("/hires/%d/lost" % ident, "Lost", "warn"), " "]
        body.append('<a href="/hires/%d/void">Void this hire</a></p>' % ident)
        if h["state"] == "out":
            body.append("<p>Returned damaged and Lost charge the days and keep the whole deposit; the unit goes to repair, or is marked lost.</p>")
    return page("Hire #%d" % h["id"], "".join(body))


def void_page(db, query, ident):
    h = db.execute(HIRES + "where h.id = ?", (ident,)).fetchone()
    if h is None:
        raise Missing()
    if h["voided"]:
        raise Refused("Hire #%d is already voided." % ident, typed=False)
    how = "in cash" if h["method"] == "cash" else "to the card"
    body = ("<h1>Void hire #%d?</h1><p>A void is for a hire made by mistake. It is whole and cannot be undone: the hire stays on record, "
            "marked voided.</p><p class=\"money\">%s will be given back %s.</p>%s%s"
            '<form method="post" action="/hires/%d/void"><button type="submit" class="warn">Void hire #%d</button></form>'
            '<p><a href="/hires/%d">No, keep it</a></p>'
            % (ident, money(taken(h)), how, "<p>The unit is out and becomes available again.</p>" if h["state"] == "out" else "",
               hire_details(h, today()), ident, ident, ident))
    return page("Void hire #%d" % ident, body)


def day_page(db, query, which=None):
    now = today()
    which = which or now
    try:
        shown = day(which)
    except ValueError:
        raise Missing()
    which = shown.isoformat()
    heads = [("That day", "words")] + [(m.capitalize(), "num") for m in METHODS]
    lines = [("Deposits taken", "select coalesce(sum(deposit_cents), 0) from hires where out_day = ? and method = ?", 1),
             ("Collected at return", "select coalesce(sum(collect_cents), 0) from hires where end_day = ? and method = ? and collect_cents > 0", 1),
             ("Given back at return", "select coalesce(-sum(collect_cents), 0) from hires where end_day = ? and method = ? and collect_cents < 0", -1),
             ("Given back for voids", "select coalesce(sum(deposit_cents + coalesce(collect_cents, 0)), 0) from hires where voided_day = ? and method = ?", -1)]
    net = dict.fromkeys(METHODS, 0)
    rows = []
    for name, sql, sign in lines:
        row = [name]
        for m in METHODS:
            amount = db.execute(sql, (which, m)).fetchone()[0]
            net[m] += sign * amount
            row.append(money(amount))
        rows.append(row)
    rows.append(["Taken, less given back"] + [money(net[m]) for m in METHODS])
    counts = db.execute("select (select count(*) from hires where out_day = ?), (select count(*) from hires where end_day = ?), "
                        "(select count(*) from hires where voided_day = ?), (select coalesce(sum(charge_cents), 0) from hires where end_day = ? and voided = 0), "
                        "(select coalesce(sum(kept_cents), 0) from hires where end_day = ? and voided = 0)", (which,) * 5).fetchone()
    before, after = (shown - datetime.timedelta(1)).isoformat(), (shown + datetime.timedelta(1)).isoformat()
    body = ("<h1>Day %s%s</h1><p><a href=\"/day/%s\">← %s</a>%s</p>"
            "<p class=\"count\">%s out, %s ended, %s voided that day.</p>%s"
            "<p class=\"money\">Cash the drawer should have gained: %s</p>"
            "<dl><dt>Charges of hires ended that day</dt><dd>%s</dd><dt>Deposits kept for damage or loss</dt><dd>%s</dd></dl>"
            "<p>Hires ended that day and voided since are left out of the two lines above.</p>"
            % (which, " (today)" if which == now else "", before, before,
               ' · <a href="/day/%s">%s →</a>' % (after, after) if which < now else "",
               plural(counts[0], "hire went", "hires went"), counts[1], counts[2], table(heads, rows, ""), money(net["cash"]),
               money(counts[3]), money(counts[4])))
    return page("Day", body)


def export(db, query):
    out = {}
    for name in ("tools", "units", "customers", "hires"):
        rows = [dict(row) for row in db.execute("select * from %s order by id" % name)]
        for row in rows:
            for key in ("barred", "voided"):
                if key in row:
                    row[key] = bool(row[key])
        out[name] = rows
    return 200, json.dumps(out, indent=1), "application/json"


# ---- what changes the record ----

def add_tool(db, form):
    made = db.execute("insert into tools (name, rate_cents, deposit_cents) values (?, ?, ?)", tool_fields(form))
    return "/tools/%d" % made.lastrowid


def tool_fields(form):
    return (text(form, "name", "The name", 1, 80), cents(form, "rate", "The rate a day", 1, 100000),
            cents(form, "deposit", "The deposit", 0, 500000))


def edit_tool(db, form, ident):
    one(db, "tools", ident)
    db.execute("update tools set name = ?, rate_cents = ?, deposit_cents = ? where id = ?", tool_fields(form) + (ident,))
    return "/tools/%d" % ident


def free_number(db, number, but=0):
    other = db.execute("select id from units where number = ? collate nocase and id != ?", (number, but)).fetchone()
    if other:
        raise Refused("There is already a unit %s: no two units have one number." % number)


def add_unit(db, form):
    if not form.get("tool_id", "").isdigit() or not db.execute("select 1 from tools where id = ?", (form["tool_id"],)).fetchone():
        raise Refused("There is no such tool to add a unit to.")
    number, note = unit_number(form), text(form, "note", "The note", 0, 500)
    free_number(db, number)
    db.execute("insert into units (tool_id, number, note) values (?, ?, ?)", (int(form["tool_id"]), number, note))
    return "/tools/%d" % int(form["tool_id"])


def edit_unit(db, form, ident):
    unit = one(db, "units", ident)
    number, note = unit_number(form), text(form, "note", "The note", 0, 500)
    free_number(db, number, ident)
    db.execute("update units set number = ?, note = ? where id = ?", (number, note, ident))
    return "/tools/%d" % unit["tool_id"]


def move_unit(db, form, ident, move):
    unit = one(db, "units", ident)
    was, becomes, label, _ = MOVES[move]
    if unit["state"] not in was:
        raise Refused("Unit %s is %s: nothing was changed." % (unit["number"], UNIT_STATES[unit["state"]]), typed=False)
    db.execute("update units set state = ? where id = ?", (becomes, ident))
    return "/tools/%d" % unit["tool_id"]


def customer_values(form):
    return (text(form, "name", "The name", 1, 80), phone(form), text(form, "id_ref", "The ID shown", 1, 40),
            text(form, "company", "The company", 0, 80))


def add_customer(db, form):
    made = db.execute("insert into customers (name, phone, id_ref, company) values (?, ?, ?, ?)", customer_values(form))
    return "/customers/%d" % made.lastrowid


def edit_customer(db, form, ident):
    one(db, "customers", ident)
    db.execute("update customers set name = ?, phone = ?, id_ref = ?, company = ? where id = ?", customer_values(form) + (ident,))
    return "/customers/%d" % ident


def bar_customer(db, form, ident, how):
    one(db, "customers", ident)
    db.execute("update customers set barred = ? where id = ?", (1 if how == "bar" else 0, ident))
    return "/customers/%d" % ident


def add_hire(db, form):
    who = form.get("customer_id", "")
    customer = db.execute("select * from customers where id = ?", (who,)).fetchone() if who.isdigit() else None
    if customer is None:
        raise Refused("There is no such customer to hire to.")
    number = unit_number(form, "unit")
    days = whole(form, "days", "The days asked for", 1, 90)
    if form.get("method") not in METHODS:
        raise Refused("Choose how the deposit is paid: cash or card.")
    unit = db.execute("select u.*, t.name, t.rate_cents, t.deposit_cents from units u join tools t on t.id = u.tool_id "
                      "where u.number = ? collate nocase", (number,)).fetchone()
    if unit is None:
        raise Refused("There is no unit %s." % number)
    if unit["state"] != "available":
        raise Refused("Unit %s (%s) is %s and cannot be hired out." % (unit["number"], unit["name"], UNIT_STATES[unit["state"]]))
    if customer["barred"]:
        raise Refused("%s is barred and gets no new hire." % customer["name"])
    out = db.execute("select count(*) from hires h where h.customer_id = ? and " + OUT, (customer["id"],)).fetchone()[0]
    if out >= MOST_OUT:
        raise Refused("%s has %d units out, which is the most one customer may have." % (customer["name"], out))
    now = today()
    made = db.execute("insert into hires (unit_id, customer_id, method, days, rate_cents, deposit_cents, quoted_cents, out_day, due_day) "
                      "values (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                      (unit["id"], customer["id"], form["method"], days, unit["rate_cents"], unit["deposit_cents"],
                       days * unit["rate_cents"], now, (day(now) + datetime.timedelta(days)).isoformat()))
    db.execute("update units set state = 'out' where id = ?", (unit["id"],))
    return "/hires/%d" % made.lastrowid


ENDS = {"return": ("returned", "available"), "damaged": ("damaged", "repair"), "lost": ("lost", "lost")}


def end_hire(db, form, ident, how):
    hire = one(db, "hires", ident)
    if hire["voided"] or hire["state"] != "out":
        raise Refused("Hire #%d is not out: it is %s. Nothing was changed." % (ident, state_of(hire)), typed=False)
    state, unit_state = ENDS[how]
    now = today()
    kept_days = max(1, (day(now) - day(hire["out_day"])).days)
    charge = kept_days * hire["rate_cents"]
    kept = hire["deposit_cents"] if state != "returned" else 0
    db.execute("update hires set state = ?, end_day = ?, days_kept = ?, charge_cents = ?, kept_cents = ?, collect_cents = ? where id = ?",
               (state, now, kept_days, charge, kept, charge + kept - hire["deposit_cents"], ident))
    db.execute("update units set state = ? where id = ?", (unit_state, hire["unit_id"]))
    return "/hires/%d" % ident


def void_hire(db, form, ident):
    hire = one(db, "hires", ident)
    if hire["voided"]:
        raise Refused("Hire #%d is already voided." % ident, typed=False)
    db.execute("update hires set voided = 1, voided_day = ? where id = ?", (today(), ident))
    if hire["state"] == "out":
        db.execute("update units set state = 'available' where id = ? and state = 'out'", (hire["unit_id"],))
    return "/hires/%d" % ident


GETS = [(r"/", desk), (r"/hires", hires_out), (r"/overdue", overdue), (r"/ended", ended), (r"/tools", tools),
        (r"/tools/(\d+)", tool_page), (r"/tools/(\d+)/edit", tool_edit), (r"/units/(\d+)/edit", unit_edit),
        (r"/customers", customers), (r"/customers/(\d+)", customer_page), (r"/customers/(\d+)/edit", customer_edit),
        (r"/hires/(\d+)", hire_page), (r"/hires/(\d+)/void", void_page), (r"/day", day_page),
        (r"/day/(\d{4}-\d\d-\d\d)", day_page), (r"/export\.json", export)]
POSTS = [(r"/tools", add_tool), (r"/tools/(\d+)/edit", edit_tool), (r"/units", add_unit), (r"/units/(\d+)/edit", edit_unit),
         (r"/units/(\d+)/(repaired|withdraw|restore|found)", move_unit), (r"/customers", add_customer),
         (r"/customers/(\d+)/edit", edit_customer), (r"/customers/(\d+)/(bar|unbar)", bar_customer), (r"/hires", add_hire),
         (r"/hires/(\d+)/(return|damaged|lost)", end_hire), (r"/hires/(\d+)/void", void_hire)]


def groups(found):
    return [int(group) if group.isdigit() and len(group) < 12 else group for group in found.groups()]


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, *args):
        pass

    def answer(self, status, body, kind="text/html; charset=utf-8", location=None):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "same-origin")
        if location:
            self.send_header("Location", location)
        self.end_headers()
        self.wfile.write(data)

    def say(self, status, title, words, more=""):
        self.answer(*page(title, "<h1>%s</h1><p class=\"refusal\">%s</p>%s" % (esc(title), esc(words), more), status))

    def allowed(self, post):
        """Only this machine's own pages reach the shop (L0007)."""
        host = self.headers.get("Host", "")
        if host not in ("127.0.0.1:%d" % ARGS.port, "localhost:%d" % ARGS.port):
            return False
        if post:
            origin = self.headers.get("Origin")
            if origin is not None and origin != "http://" + host:
                return False
            if self.headers.get("Sec-Fetch-Site", "same-origin") not in ("same-origin", "none"):
                return False
        return True

    def serve(self, routes, form=None):
        if not self.allowed(form is not None):
            return self.say(403, "Refused", "This address answers only its own pages on this machine.")
        parts = urllib.parse.urlsplit(self.path)
        query = {name: values[0] for name, values in urllib.parse.parse_qs(parts.query, keep_blank_values=True).items()}
        for pattern, act in routes:
            found = re.fullmatch(pattern, parts.path)
            if not found:
                continue
            with LOCK:
                db = connect()
                try:
                    if form is None:
                        answer = act(db, query, *groups(found))
                        return self.answer(*answer)
                    with db:
                        where = act(db, form, *groups(found))
                    return self.answer(303, "", location=where)
                except Refused as refused:
                    return self.say(refused.status, "Not done", refused.text,
                                    "<p>Go back to the form: what you typed is still there.</p>" if refused.typed and form is not None else "")
                except Missing:
                    return self.say(404, "Not found", "There is nothing at this address.")
                finally:
                    db.close()
        other = POSTS if form is None else GETS
        if any(re.fullmatch(pattern, parts.path) for pattern, _ in other):
            return self.say(405, "Not this way", "This address is not opened this way; nothing was changed.")
        return self.say(404, "Not found", "There is nothing at this address.")

    def do_GET(self):
        self.serve(GETS)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = -1
        if not 0 <= length <= 100000:
            return self.say(413, "Not done", "Too much was sent.")
        sent = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8", "replace"), keep_blank_values=True)
        self.serve(POSTS, {name: values[0] for name, values in sent.items()})


def sample(db):
    """A small shop to look at: tools, units, customers, and hires out, late and ended."""
    if db.execute("select count(*) from tools").fetchone()[0]:
        return
    now = day(today())
    ago = lambda n: (now - datetime.timedelta(n)).isoformat()
    tools_ = [("Cement mixer 140 l", 1850, 5000), ("Hammer drill SDS", 1200, 3000), ("Floor sander", 3200, 10000),
              ("Extension ladder 7 m", 900, 2000), ("Pressure washer", 2100, 4000), ("Tile cutter 600 mm", 800, 1500)]
    db.executemany("insert into tools (name, rate_cents, deposit_cents) values (?, ?, ?)", tools_)
    units_ = [(1, "0041"), (1, "0042"), (2, "0101"), (2, "0102"), (2, "0103"), (3, "0201"), (4, "0301"), (4, "0302"), (5, "0401"), (6, "0501")]
    db.executemany("insert into units (tool_id, number) values (?, ?)", units_)
    db.executemany("insert into customers (name, phone, id_ref, company) values (?, ?, ?, ?)", [
        ("Ana Lima", "555 0101", "Driving licence 12345678", ""), ("Bo Li", "555 0102", "Passport X1234567", "Li & Sons Builders"),
        ("Maria Aparecida de Souza", "+55 (11) 91234-5678", "ID card 22.333.444-5", "")])
    hire = ("insert into hires (unit_id, customer_id, method, days, rate_cents, deposit_cents, quoted_cents, out_day, due_day, state, "
            "end_day, days_kept, charge_cents, kept_cents, collect_cents) values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)")
    db.execute(hire, (1, 1, "cash", 3, 1850, 5000, 5550, ago(1), ago(-2), "out", None, None, None, None, None))
    db.execute(hire, (3, 2, "card", 2, 1200, 3000, 2400, ago(6), ago(4), "out", None, None, None, None, None))
    db.execute(hire, (6, 2, "card", 1, 3200, 10000, 3200, ago(3), ago(2), "returned", ago(2), 1, 3200, 0, -6800))
    db.execute(hire, (9, 3, "cash", 2, 2100, 4000, 4200, ago(5), ago(3), "damaged", ago(2), 3, 6300, 4000, 6300))
    db.execute("update units set state = 'out' where id in (1, 3)")
    db.execute("update units set state = 'repair', note = 'Lance cracked, came back damaged' where id = 9")


def main():
    global ARGS
    parser = argparse.ArgumentParser(description="Tool hire: the desk of a tool hire shop.")
    parser.add_argument("--db", default="toolhire.db", help="the SQLite file that holds everything")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--today", help="run as if today were this day, YYYY-MM-DD")
    parser.add_argument("--sample", action="store_true", help="fill an empty file with a small shop to look at")
    ARGS = parser.parse_args()
    if ARGS.today:
        ARGS.today = day(ARGS.today).isoformat()
    db = connect()
    with db:
        db.executescript(SCHEMA)
        if ARGS.sample:
            sample(db)
    db.close()
    server = ThreadingHTTPServer(("127.0.0.1", ARGS.port), Handler)
    server.daemon_threads = True
    print("Tool hire is at http://127.0.0.1:%d/ and keeps everything in %s" % (ARGS.port, ARGS.db), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
