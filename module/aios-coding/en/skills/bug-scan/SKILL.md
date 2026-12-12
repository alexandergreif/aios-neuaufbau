---
name: bug-scan
description: "Finds concrete runtime errors and broken state transitions in changes. Use on a separate request or during verification in AIOS Coding."
---

# Find broken state transitions

Give a fresh, uninvolved `reviewer` the full task, applicable limits, rules, sources and test results. Require read-only work. In AIOS Coding include the entire change since the plan's base, including relevant staged, unstaged and new files. Otherwise use the scope of the request. Report missing comparison data or an unavailable reviewer as an outstanding check.

## Assignment for the reviewer

Trace each affected path from entry through callers to the observable result. Which states are possible before and after the operation? Compare sibling paths, alternative implementations and calls with different data shapes. Check repeated operations, interruptions, partial failures and recovery. Look for an input that reveals a missing branch, data loss or a decision that outlives its intended use.

For each defect report file and line, starting state, triggering sequence, expected and actual outcome, impact and the smallest suitable fix. Separate hypotheses and gaps from confirmed defects. Say which paths you checked even if there are no findings. Make no changes or external calls.

## Return

Return the unmodified report and the actual context identifier to the caller. Only the workflow records evidence for the state measured before the check. Keep code review and any required approval of the diagnosis separate.
