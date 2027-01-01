# Data-integrity appendix (finance and other high-stakes dashboards)

Use this when the design displays account balances, transactions, liabilities, billing information, or comparisons.

## Required distinctions

- **Balance snapshot:** value at a specific refresh/as-of time; may change independently of transaction time window.
- **Posted purchase:** settled/posted card purchase; distinguish pending and authorizations.
- **Posted payment:** historically recorded card payment; not a future plan, and not necessarily proof that a currently reported minimum has been satisfied.
- **Refund/credit:** negative spending or credit event that requires explicit category and sign handling.
- **Minimum / due date:** issuer-reported billing metadata when supplied; never imply a payment is scheduled or currently unpaid from its existence alone.
- **Net cash:** a defined arithmetic snapshot (scope included cash minus scope included card balances), not an available-to-spend promise.

## Metrics checklist

For each number, document sign conventions, currency, timezone, current account selection, date inclusivity, posted vs pending policy, reversals/duplicates, coverage start/end, refresh timestamp and stale-state policy.

For comparisons, make periods comparable: month-to-date vs equivalent days of previous month, not full previous month; incomplete history is not zero. For monthly balance charts use observed snapshots or justified reconstruction with completeness checks. Treat missing periods as gaps, not zeros.

## Integration safeguards

- Verify actual source API and provider products in target repo before representing fields as available.
- If Plaid is used, Liabilities billing fields can be optional or institution-dependent; syncing Transactions does not itself guarantee due dates or minimums.
- Prevent test fixtures from leaking to production analytics or balances.
- Never include banking access tokens, credentials or sensitive identity details in artifacts.

## Good acceptance tests

- A payment decreases current card balance and cash but does not get counted twice in net cash.
- Changing card filters changes all related amounts and drilldowns consistently.
- Missing due date shows a quiet unavailable state, not a fabricated schedule.
- Partial history yields a coverage explanation and suppresses invalid averages/comparisons.
- Empty real dataset and actual $0 remain distinguishable.
