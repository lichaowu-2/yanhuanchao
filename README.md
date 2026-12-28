# Yanhuanchao · 燕还巢 1.5.1

**After you clear a Claude Code session, the new one has forgotten how you like to work and where things stood. Yanhuanchao hands it back your working instructions, a handoff written from the transcript, and reminders that come due at a set time.**

Needs Claude Code 2.1.295+ and Python 3.9+ (standard library only, nothing to install) · [中文](README.zh.md)

A mirror carries your working instructions across a Claude Code clear. A separate session writes a short handoff from the transcript. Hooks give the next session the mirror, the handoff location and timed letters. **Letters never wake an idle session.** They wait for a prompt or a tool completion. You decide when to clear.

We use this workflow in our studio and share it here for anyone who finds it useful. Maintenance is occasional. We do not accept change submissions.

## One round

1. In the project root run `/yanhuanchao:start`. Replace the mirror template at the printed path. The path is printed on every run. The fork waits without a running process.
2. Work normally. Try `/yanhuanchao:letter --due +2h --text "Check the export." --void after=+4h`.
3. Run `/yanhuanchao:handoff`. Wait for background completion. Let the main session review omissions and add events since the cutoff. Review the result yourself.
4. When you decide to clear, use `/clear`. If you may miss the last message, above all with an automatic clear of your own, [last words in review-desk](https://github.com/lichaowu-2/review-desk#last-words) can save it for you first. Say something to receive elapsed time and any pending delivery. Have Claude read the entire handoff. Run `/yanhuanchao:start` again for a new fork.

## Install locally

Requires Claude Code **2.1.295+** for fail-closed clone writes (target 2.1.355), a working authenticated `claude` executable, and Python 3.9+ with its standard library. Full rounds have been run in live scripted sessions on Windows 11 with Claude Code 2.1.355, not by typing in a terminal. macOS and Linux are **untested**. If npm installed Claude Code on Windows, the command is claude.cmd. That path was only tested with a stand-in claude.cmd, not with a real npm installation. It cannot take project or data paths that contain any of `& | < > ^ % !`.

From Claude Code, replace the example with the absolute path to this checkout.

```text
/plugin marketplace add /absolute/path/to/yanhuanchao
/plugin install yanhuanchao@yanhuanchao
```

Restart Claude Code and check the plugin and its hooks. Hooks launch `python3` directly with an argument array. A python3-only installation needs no alias. If only `python` works, replace `python3` in hooks/hooks.json and the four skills before installing. On Windows use a real executable on PATH, avoid the Microsoft Store redirect named python3 (`python3 --version` prints nothing useful there), and use forward slashes in paths. No shell wrapper is needed. The Python launcher for clone subprocesses requests no console window.

## Commands

Open all sessions in the same project root. A later cd into a subfolder does not matter. Run skills with the prefix `/yanhuanchao:`.

| Skill | Behavior |
| --- | --- |
| start | Fork before work. Repeating replaces the waiting writer. |
| start --take-over | Fork, assume ownership, then print the wake context and due letters. If the fork fails, the main session stays the same and the letters stay pending. Check the current owner first. |
| handoff | Resume the writer. Do not edit handoff.md until completion. Another run starts at the last successful byte boundary. If a run was killed, the next one tells you when it can start (handoff_timeout plus two minutes). |
| handoff --session OLD_ID | Recover a missed round after a recognized clear using the old fork and transcript. The wake message names a segment only if it still has a fork. |
| letter --list / letter --cancel ID | Inspect full pending messages or cancel one. |
| status / status --dry-run | Inspect checks or preview a clear without writing. A Read event cannot prove comprehension. |

For a scheduler, invoke from the plugin directory. No session ID is needed.

```sh
python3 -B scripts/yanhuanchao.py letter --project "/path/to/project" --due "tomorrow 09:00" --file note.txt --void "file-changed=plan.md" --void after=+3d
```

Use --text or --file, up to 2,000 characters. Times accept ISO date and clock with optional offset, +35m, +2h, +3d or tomorrow HH:MM. Minutes and hours measure elapsed time. Days follow local wall time. Give an explicit offset for ambiguous clocks. Any void rule suffices. If a rule cannot be checked, or a file takes too long to read, the letter is still delivered with a note. Relative paths, including --file, start at the project. Files over 50 MiB use size and modification time, others SHA-256. Without rules a letter stays pending until delivery or cancellation. If the hook is killed after printing a letter but before recording the delivery, that letter arrives once more. Mail may be queued before start.

## Cost and limits

**On Claude Opus 5.6 you can clear a little later than on 5.5.** After we switched to 5.6, replies were longer on average, context grew faster, and catching up after a clear took about twice as much reading. By our own records, the cheapest point to clear moved somewhat later. That is one studio's records, simulated at API prices; your work may differ, so judge for yourself.

The fork uses another Claude session and your quota. Measured twice, each in a tiny session of a few messages (the first had about 24,000 tokens of context; Claude Sonnet 5.6, Windows, 2026-12-25): start $0.10 and $0.03, handoff $0.08 and $0.09 at API prices, as reported by `claude -p`, with no correction round. The main session's own usage is not included. Longer sessions cost more. We have not measured one. Local bookkeeping makes no network requests. Running Claude requires normal model access.

- No automatic clear, wake-up or daemon. Only one main session per directory. Uncertain clear matching leaves ownership unchanged. Use start --take-over to reconnect.
- Checks cover format only. read.json is the writer's own report. Inspect factual claims, the fate table and possible omissions. If writing fails, use templates/handoff.md manually. A manual edit does not advance the automatic checkpoint.
- Parsing depends on private transcript formats. Inspect unknown.jsonl. Very large rounds can exceed context or time limits. A missed hook, an unavailable transcript or concurrent clears can require manual recovery.
- This version was rewritten from our internal workflow. It uses separate code and lacks the same long-term studio use.

## Local data and configuration

`~/.yanhuanchao` (override with an absolute `YANHUANCHAO_HOME` outside your repositories) stores **plaintext including verbatim user messages, tool arguments and results**. Protect it like your transcripts. Each canonical project path hashes to its own directory. Status shows it. Keep mirror.md, handoff.md, handoff_history/, letters.jsonl, letters_log.jsonl, letters_bad.jsonl and letters_log_bad.jsonl (lines it could not read), state.json, material/ and log.txt private. History and failed outputs remain. Before removing obsolete fork transcripts through Claude's session management, match IDs against state.json history and make sure no recovery needs them. Claude transcript lookup honors CLAUDE_CONFIG_DIR.

Optional config.json directly under the data root uses seconds and character counts.

```json
{"model":null,"start_timeout":180,"handoff_timeout":1200,"injection_limit":9000,"part_size":60000}
```

Save mirror.md as UTF-8. With null the launcher uses a recorded main model when available, otherwise Claude's resume default. Set model explicitly to guarantee a particular model. Injection budgets support 7000–9000 characters to leave room for three letters on ordinary delivery.

[Adaptation](docs/ADAPTING.md) · [Design](docs/DESIGN.md) · [Live checklist](tests/MANUAL.md) · [中文](README.zh.md)

Run offline tests from the checkout with `python3 -B -m unittest discover -s tests -v`.

## Changes

**1.5.1**

- Hooks and skills keep to the project folder after a cd into a subfolder.
- start and handoff work with the claude.cmd that npm installs on Windows (tested with a stand-in only), and refuse a claude found in the project folder.
- letter --file is resolved from the project folder.
- A letter whose condition cannot be checked, or not in time, is delivered with a note. Normally it no longer holds back the others. A letter with many slow conditions may still leave later letters for the next delivery.
- A mirror that is not UTF-8 is reported, and everything else is still delivered.
- Unreadable lines in letters.jsonl are kept in letters_bad.jsonl.
- A handoff page written by hand after an interrupted commit is kept in handoff_history/ before the commit is completed.
- Text in tool results can no longer pass for something the user said in the material.
- The same words typed twice while Claude is busy are both kept. The exception is records with neither a time nor a UUID, where only one is kept.
- The project lock is held by the operating system and ends with its process. A process that pauses for a long time keeps it, and others report that the project is busy instead of losing letters.
- A damaged letters_log.jsonl no longer makes the same letter arrive again and again. Unreadable lines go to letters_log_bad.jsonl.
- Letters that share an ID after hand editing get separate IDs, never one that another letter in the file already has. IDs listed before the upgrade may have changed, so list the letters again before you cancel one.
- start --take-over delivers letters only after the fork succeeds.
- After two clears in a row, the wake message no longer suggests a recovery that cannot work. It names the earlier segment that can still be written up, even if that clear happened before the upgrade.

LICHAOWU · [PolyForm Shield 1.0.0](LICENSE)
