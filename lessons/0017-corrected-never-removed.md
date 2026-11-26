# L0017 — Customers and pets can be corrected, and nothing is removed

## Reason
A mistyped name or phone number has to be fixable, or it stays wrong on
every later sale and booking. Removing is a different thing: sales and
appointments point at customers, pets and products, and a record that
vanishes takes their meaning with it. So a customer's name and phone and a
pet's name and species can be changed, under the same bounds as when they
were entered (L0008); the row keeps its id, a pet keeps its customer, and
there is no way to delete a customer, a pet or a product.

## Source
The person, run 002, 2026-11-19 (answer 4 of 4: "Edit customers and pets, no
removal"). In run 001 only products could be edited.
Kept by the person, run 004, 2026-11-19 (answer 2 of 3: a pet stays with the
customer it was entered under).
Accepted by the person on 2026-11-19 (run 005), from a one-line summary of this lesson given in another session; the person has not read this file.

## State
local · carried by: L1501
Until run 015 a candidate, as this product's answer to the question "corrected, never removed" (card 1, now L1501), asked before of other products. The question was ruled on: the ruling and the person's words are in `rulings/2026-11-26-first-queue.md`. The rule the products share is carried as practice by L1501, whose case is general. This lesson stays in force for this product and keeps what is its alone: which records of the pet shop can be corrected (customers and pets, and products since run 001), that a pet stays with its customer, and that a correction is held to the bounds of L0025. The pet shop has no mark for what is no longer used.
- pet shop: the person's answer, run 002 (answer 4 of 4), kept in run 004

## What would be a regression
An edit that skips a bound, changes another row, gives the row a new id or
moves a pet to another customer; or any address that removes a customer, a
pet or a product.
