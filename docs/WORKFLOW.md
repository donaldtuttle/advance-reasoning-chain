# ARC workflow

## Check the requested work first

Before drafting, after an interruption and before stopping, compare the current goal
with the original request and any later changes. Keep advice and status requests
within their stated scope. For each applicable action, record its state.

| State | What to do |
|---|---|
| `COMPLETED_WITH_EVIDENCE` | Point to a current observation, result or deliverable. A failed test can answer a request to run it. A requested fix still needs a verified repair. |
| `BLOCKED_WITH_EVIDENCE` | Identify the missing prerequisite or observed error and the work it prevents. Finish any independent work. |
| `OUTSTANDING` | Continue the available, authorized work and check the result. |

If a blocker remains, report what succeeded, what is blocked and what remains.
Use `NEXT_PROMPT:` for the smallest actionable request that would unblock the work.
If no such request exists or the user forbids follow-ups, give a plain blocked report.
Never use `CHAIN_COMPLETE:` while required work is blocked or still possible.

## Decide whether a follow-up would help

1. Start with the active goal and answer the request completely.
2. Freeze the [Minimal ARC Control Record](CONTROL_RECORD.md) after the work check clears.
3. Consider follow-ups supported by that record and score their value to the goal.
4. If no candidate scores at least 2 for goal value, end with `CHAIN_COMPLETE:` and a reason.
   Otherwise choose one prompt using goal value, expected effect and the tie-breakers
   in the [skill](../skills/advance-reasoning-chain/SKILL.md), then end with `NEXT_PROMPT:`.

Explicit output restrictions and stop requests take precedence.

## Regression example

An earlier report says a diagnostic passed. The user asks for a fresh check and a saved report.
Citing the old result and declaring completion would leave both actions outstanding.
Run the diagnostic when possible and verify the new evidence. If a required input is
missing, save the independent findings and identify the input. If the user asks only
what the earlier report said, answer from that report without running anything.
