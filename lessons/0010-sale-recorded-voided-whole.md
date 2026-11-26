# L0010 — A sale records its method and the amount the server computed; it is never edited, only voided whole, once

## Reason
The record of a sale is what the shop reconciles the till against. The
amount comes from the shop's prices at that moment, not from the form, and
stays as it was when prices change later. A mistake is corrected by voiding
the whole sale, which returns its stock once; the voided sale stays on record.

## Source
The person, run 001, 2026-11-19 (answers 8 and 9).
Accepted by the person on 2026-11-19 (run 005), from a one-line summary of this lesson given in another session; the person has not read this file.

## State
local · carried by: L1505
Until run 015 a candidate, as this product's answer to the question "a sale is voided whole" (card 7, now L1505), asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-11-26-first-queue.md`. The rule the products share is carried as practice by L1505, whose case is general. This lesson stays in force for this product and keeps what is its alone: that a pet shop sale records its method and its customer, keeps the prices of its moment, and returns its stock once when voided.
- pet shop: the person's answers, run 001 (8 and 9)

## What would be a regression
A total taken from the form, a method outside cash, card and other, a
finished sale whose lines or amount change, a second void that returns the
stock again, or a voided sale that disappears.
