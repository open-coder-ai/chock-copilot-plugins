---
name: task-scope
description: "Keeps an agent inside the task. A person commits .chock/task-scope, one glob per line, read from HEAD only. No file means no task and all is allowed. A shell guard (best effort) and an Edit/Write gate refuse a write, delete, rename or symlink outside the globs. The policy refuses every turn's end, whatever the shell did. The engine's re-entry cap (REENTRY_CAP = 3, _chock_runtime.py:2007, 2215-2224) turns that into a warning after 3 refused stops in a row or when its stop record cannot be written. At commit it asks. Always writable: .followups.md. A ** crosses folders, unlike * and ?. A trailing / is the folder and all under it. Globs are case-sensitive. An absolute path outside the repo is not checked. Misses: writes a script makes, a hard link, a file changed and reverted within one turn, a changed binary file at the turn's end, CI (event scripts do not run there)."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: hooks/hooks.json
---

# Keep an Agent Inside Its Task

Keeps an agent inside the task. A person commits .chock/task-scope, one glob per line, read from HEAD only. No file means no task and all is allowed. A shell guard (best effort) and an Edit/Write gate refuse a write, delete, rename or symlink outside the globs. The policy refuses every turn's end, whatever the shell did. The engine's re-entry cap (REENTRY_CAP = 3, _chock_runtime.py:2007, 2215-2224) turns that into a warning after 3 refused stops in a row or when its stop record cannot be written. At commit it asks. Always writable: .followups.md. A ** crosses folders, unlike * and ?. A trailing / is the folder and all under it. Globs are case-sensitive. An absolute path outside the repo is not checked. Misses: writes a script makes, a hard link, a file changed and reverted within one turn, a changed binary file at the turn's end, CI (event scripts do not run there).

```
scope: .chock/task-scope (globs; HEAD only; person commits it); none: allow all; no glob: .followups.md only; always: .followups.md; * ? in segment, ** spans, trailing / folder, case-sensitive
never(agent): change(outside scope|.chock/task-scope); at(tool_use): refuse; at(turn_end): refuse (engine: warns after 3 in a row); at(commit): ask(person: CHOCK_ALLOW=task-scope); on(refused): revert|record(.followups.md)|ask(person: widen scope)
```

This policy is enforced in this client by a PreToolUse hook installed with the plugin, subject to the fail conditions stated in the plugin description. Its write gate is enforced in this client by the PreToolUse and Stop hooks installed with the plugin, subject to the fail conditions stated in the plugin description. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
