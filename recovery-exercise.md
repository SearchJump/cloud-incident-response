# Critical-service recovery tabletop

This tabletop exercise uses a synthetic payments-service scenario. An identity incident interrupts a back-office payments service. Decide when to resume writes while preserving evidence.

| Dependency | Required before | Decision and verification |
| --- | --- | --- |
| Identity provider and audit collection | Any operator action | Identity lead verifies responder access, revokes affected sessions, and confirms audit ingestion. |
| Ledger and reconciliation data | Posting payments | Database owner restores a clean snapshot to an isolated environment and checks journal continuity and balances. |
| Payments application | Resuming external traffic | Service owner verifies health with a synthetic transaction and checks that replaying its identifier cannot double-post. |
| Settlement reporting | Finance close | Finance owner reconciles totals and records exceptions before distribution. |

Record the decision time in UTC, evidence reference, accountable role, rollback trigger and outstanding risk at each step. If balances differ, keep posting paused and escalate to the finance owner. No restoration times or real sign-offs are asserted.
