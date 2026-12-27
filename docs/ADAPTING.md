# Adapting Yanhuanchao

## Map and lifecycle

.claude-plugin/ identifies the package and local marketplace. hooks/hooks.json passes the event name to scripts/yanhuanchao.py. skills/ supplies current session IDs and background execution instructions. prompts/ separates waiting, reading, writing, return format and one repair. templates/ holds the two pages. tests/ contains offline unittest cases, a subprocess double and a live checklist.

start records the main ID and a complete-line offset before forking. An older fork stays in state history. handoff fixes the next boundary, renders records under material/, resumes the fork with stdin (find_claude and run_claude also handle the claude.cmd that npm installs on Windows), validates its five files, then commits the page, history, queue and checkpoint under one lock. That lock is an operating system lock on the file named lock. The file stays in place and its age means nothing, so do not add a cleanup for it. A failed validation gets one correction. Recovery replays complete replacement images from commit.json under the same lock. This gives recoverable consistency across files. External readers can see intermediate versions during replacement.

Hooks find the project through CLAUDE_PROJECT_DIR, since the cwd they receive follows cd. The skills pass the same folder with --project.

SessionEnd records a clear. SessionStart claims a unique matching event within ten seconds or defers a missing match to the next UserPromptSubmit. A non-main match is consumed silently. A pending wake survives an interrupted output. Only a flushed output counts as delivery. A crash immediately afterwards can duplicate mail. PostToolUse checks the next due time and observes handoff Reads. UserPromptSubmit can also come from automation, agents or messages. It measures time to the first submit event, which can precede a human reply.

**Order observation** In live clears on Windows with Claude Code 2.1.355, SessionEnd had always run before SessionStart. We only have a few such clears, and nothing guarantees that order, so the offline tests cover both. Record your own trace with tests/MANUAL.md. Two overlaps are ambiguous when both records are visible. A later clear cannot be predicted. SessionEnd has 1.5 seconds shared across hooks. Keep its own work below one second. Slow filesystems can exhaust any hook budget.

## Five common changes

1. Edit the project's mirror.md. The shipped mirror is the unwritten sentinel. Keep actual text within 4000 characters.
2. Translate headings freely. For section changes coordinate templates/handoff.md, MARKERS, check_page, prompts/write.md and tests. Markers go below headings.
3. Edit one prompts/ file per task. Keep all five return names synchronized with validate and the fake command.
4. Extend void rules in prepare, Project.letters and expired together. Cover malformed input and a later state change. Never treat unreadable files as absent.
5. Set model in the data root config.json. ask applies it to fork and resume. Keep the tool allowlist, strict MCP setting, real-path guard and onFailure block together. The guard hook is passed to the clone with --settings and runs on the same Python as the script. Do not move it into hooks/hooks.json. There it would block every write in every session wherever that interpreter is missing. Windows rules look like Write(//f/work/out/**).

## Invariants

- Check expiry during delivery because conditions can change while a letter waits. If a condition cannot be checked or takes too long, deliver the letter and say so. One letter must never hold back the rest.
- Ordinary hooks log failures and exit successfully so a project error cannot interrupt work. Only the clone write guard must fail closed.
- Bound context and put the mirror and handoff location first. Above 10000 characters Claude can show only a 2000-character preview.
- Prior letters are evidence only. They cannot authorize an action.
- Keep complete material. Any selection can erase a deciding detail.
- Keep all delivery in deliver. Splitting responsibility can leave each path expecting another to send.
- Validate the marked transcript adapter with real, private samples as well as fixtures. Synthetic rows cannot reveal new fields or event shapes. Known bookkeeping lines are listed in METADATA and counted in index.md. Anything else goes to unknown.jsonl. Add a type to METADATA only after checking that it holds no conversation text. Inspect unknown lines before sharing any examples.
