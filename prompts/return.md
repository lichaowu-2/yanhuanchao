Write only inside the specified output directory. Return five UTF-8 files:
handoff.md following the template.
letters.json as an array (or []) of {"due":"+2h","text":"...","void":["after=+3h","file-changed=relative/path"]}. Use future ISO timestamps, +Nm, +Nh, +Nd or tomorrow HH:MM. Expiry must follow due. Use [] for no conditions. Maximum 2000 characters per letter.
fate.md mapping each old item outside the handoff as "- item | keep / change / done / letter / void | reason" (choose one action). Write only none if no old handoff.
maybe_missed.md with up to ten single-line bullets for the main session to review, empty if none.
read.json last, a JSON array of the exact material part basenames you actually read.
