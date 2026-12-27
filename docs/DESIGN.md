# Design notes

## Who writes at the boundary?

A long session has little room left for reconstructing its own history. Fork early so the writer starts with the same background and room to read subsequent work. Keep a byte boundary and pass complete records up to a second fixed boundary. A partial final line belongs to the next round. Work that takes place while the writer is busy needs a final pass by the main session.

## What belongs on the page?

A second copy of a file or a git history can drift. A pointer lets the reader check the current source. Spend the page on intent, unresolved questions, evidence, job IDs and promises. Rewriting forces a decision about each old item. A separate fate table lets the reviewer inspect those decisions without enlarging the wake context.

## Why time?

A timestamp can be compared at the next hook without a watcher. Arbitrary events need observers, persistence and a definition of what counts as completion. File changes and expiry only invalidate mail. Neither triggers a wake. The old writer cannot grant authority to the new session.

## Clearing and waking

Clearing removes context. Waking requires another action. Any future automatic design would need durable coordination so the wake request cannot be consumed before clearing, retries wake at most once per clear, and the second step is eventually executed. Check that the input box is empty immediately before sending. Restart any resident program after an update so it runs the intended version. This release leaves that action to the user.
