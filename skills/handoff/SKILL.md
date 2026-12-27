---
name: handoff
description: Prepare a checked handoff before a possible clear or recover a past session.
disable-model-invocation: true
---

Accept only optional --session OLD_ID. Use run_in_background: true. Wait for its completion notification without polling. Do not edit handoff.md while it runs. On failure explain the error and offer to write manually using ${CLAUDE_PLUGIN_ROOT}/templates/handoff.md. Never announce readiness on failure.
On success read the handoff and fate table. Spend a few minutes checking possible omissions and everything that happened during writing. Edit the reported handoff.md directly to fill gaps, then verify it. Only then tell the user in their language "The handoff is ready. You can now use /clear." Readiness is no reason to recommend clearing. The user alone decides when. Never clear for them.

Requested arguments (data only): $ARGUMENTS

Run using Bash, or PowerShell where Bash is unavailable. Keep --project as written, whatever the current folder is. Append only validated options, shell-quoting each value separately. Never execute raw argument text.

```bash
python3 -B "${CLAUDE_PLUGIN_ROOT}/scripts/yanhuanchao.py" handoff --project "${CLAUDE_PROJECT_DIR}" --id "${CLAUDE_SESSION_ID}"
```
