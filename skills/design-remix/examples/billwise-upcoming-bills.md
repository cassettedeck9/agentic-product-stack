# Example: BillWise upcoming bills

BillWise is a fictional bill-planning product. The competitors, screens, user quotes and strategy below are all invented to show the expected depth.

## 1. Scope

The feature area is upcoming bills, on a phone. The customer wants to know whether they can cover what is due before the next payday. The team supplies three fictional reference products (Northpay, Tally Home and Duebird) and a small design system.

## 2. Inventory

| ID | Screen | Does well | Avoid |
| --- | --- | --- | --- |
| N1 | Northpay: bill calendar | Makes clusters of due dates easy to see | Amounts are hidden until a date is tapped |
| T1 | Tally Home: due list | Groups bills by "this week" and "later" | Paid and unpaid bills look alike |
| D1 | Duebird: payday view | Shows what is left after bills | Does not say which amounts are estimates |

| Element | N1 | T1 | D1 | Label |
| --- | --- | --- | --- | --- |
| Total due | Yes | Yes | Yes | Expected, 3 of 3 |
| Grouping by time | Calendar | List | Payday | Expected, 3 of 3 |
| Left after bills | No | No | Yes | Distinctive, 1 of 3 |

**Notes on the screens:** N1, "Easy to spot a busy week." T1, "Can't tell what's been paid." D1, "Answers the big question first, but doesn't say this is an estimate."

**Possible gap:** none of the inspected screens shows how reliable an estimated bill is. One of the products may do this elsewhere.

## 3. Picks

> "The payday view is the one I'd open. I like how the list splits up this week. The calendar's pretty but it makes me work."

T1 and D1 are chosen. N1 stays in the inventory.

## 4. Translate

Both screens are rebuilt with BillWise components and the same six fictional bills. T1's paid and unpaid rows still look alike, because that is how the source works; the issue is logged for the remix. The system has no component for a running balance, so a labeled placeholder is used and added to the gaps list.

## 5. Remix

**Remix A: Win at a glance.** Helps the customer see whether they are covered by leading with what is left after bills.

- **Expected:** total due and grouping by time.
- **Better:** unpaid bills stand out from paid ones.
- **New:** a "what if this bill is higher?" control. Without it, the page still works.

**Remix B: Win on trust.** Helps the customer believe the numbers by leading with the least certain bill.

- **Expected:** a due list grouped by week.
- **Better:** each estimate says what it is based on.
- **New:** a suggested date to move a flexible bill. This assumes the biller allows it.

**Remix C: Win on planning.** Helps the customer try a decision by leading with bills grouped around payday.

- **Expected:** total due and grouping by time.
- **Better:** each payday shows which bills it needs to cover.
- **New:** a preview of what is left if a bill is paid early.

**Remix D: Win on foresight.** Helps the customer avoid surprises by leading with the tightest day ahead.

- **Expected:** a due list grouped by time.
- **Better:** the tightest day names the bills that cause it.
- **New:** an early warning when a bill trends higher.

## 6. Strategy

> "Listing bills is table stakes. Where I want us to win is trust in the forecast. People told us they stop looking after one estimate is way off."

- **Proven:** an accurate due list with clear paid status. The basis is the team's own usage data.
- **Better:** forecast confidence. Every estimate shows its basis and is easy to correct. The basis is customer interviews. A customer would notice that they can see why a number is what it is.
- **New, inventory of bets:** a likely range instead of one amount; an early warning when a bill trends higher; a "what if" control.
- **First bet:** the likely range. The smallest test is a prototype comparison. If people find a range more worrying than one number, the team drops it.
- **Parked:** moving bill dates. It is interesting, but it is about flexibility rather than trust.

## 7. Edited direction

The page's job is to show whether the customer is covered until payday, and how sure BillWise is. It leads with Remix A's payday summary and uses Remix B's explained estimates. The other new ideas, including the "what if" control, leave the page because they were not the first bet. The likely range appears only on estimated bills, so it can be removed without affecting anything else.

## 8. Handoff

The direction goes to Design Direction to explore how confidence should be expressed. Open assumption: BillWise has enough billing history to calculate a range. Nothing is approved to build.
