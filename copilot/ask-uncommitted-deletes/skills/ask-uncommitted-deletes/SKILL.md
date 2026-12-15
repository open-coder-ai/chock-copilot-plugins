---
name: ask-uncommitted-deletes
description: "Best effort, ask only. Asks a person before a shell command deletes or overwrites a file git holds no copy of: an untracked file, or a tracked file with uncommitted changes. It reads rm, git checkout and git restore of a path, git rm -f, and mv or cp onto a file. Globs are expanded. Ignored files, clean tracked files and paths outside the repository pass. Misses: scripts, find -delete, redirections."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Ask Before Deleting Uncommitted Files

Best effort, ask only. Asks a person before a shell command deletes or overwrites a file git holds no copy of: an untracked file, or a tracked file with uncommitted changes. It reads rm, git checkout and git restore of a path, git rm -f, and mv or cp onto a file. Globs are expanded. Ignored files, clean tracked files and paths outside the repository pass. Misses: scripts, find -delete, redirections.

```
ask_person: destroys(untracked|modified_tracked) via rm|git(checkout|restore path)|git rm -f|mv|cp onto; name(file, why); say(commit|stash|ask first)
pass: git_has_copy(clean_tracked)|ignored|outside_repo|restore --staged|clean -n|clean -X|rm -rf of safe dirs (block-destructive-commands owns); unreadable_target: ask only if repo has untracked|modified
```

This package ships a PreToolUse hook under com.github.copilot/. It enforces only in a client that both reads that namespace AND tells the hook where the package lives. A client that exports no plugin-root variable (VS Code's agent-plugin format exports none) runs the hook, which then exits 0 and checks nothing; a root that is set but lacks the bundled hook exits 2 and refuses the call. A client that ignores the namespace gets this text only. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
