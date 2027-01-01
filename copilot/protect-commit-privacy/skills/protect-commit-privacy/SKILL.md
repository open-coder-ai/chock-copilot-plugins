---
name: protect-commit-privacy
description: "Keeps the development conversation out of git history. Refuses commit, tag, PR, issue or release text that reports the request or the chat (session link, 'the user asked' opening a clause), in git and gh commands and, for commits, at commit-msg. English phrasings only: a paraphrase or another language passes, as does text the command does not show (editor, alias, script, -C). Reword to describe the change. If the phrase is product text, a person changes MARKERS."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Protect Commit Privacy

Keeps the development conversation out of git history. Refuses commit, tag, PR, issue or release text that reports the request or the chat (session link, 'the user asked' opening a clause), in git and gh commands and, for commits, at commit-msg. English phrasings only: a paraphrase or another language passes, as does text the command does not show (editor, alias, script, -C). Reword to describe the change. If the phrase is product text, a person changes MARKERS.

```
commit_message|pr_description: describe(change); never(narrate: conversation|plan|who_asked|user_quotes|session_refs|internal_doc_paths)
if(marker_hit): reword(describe the change); if(phrase is product text | sensitive_context): ask_person; no_waiver; never(edit MARKERS)  # history is published forever
```

This package ships a PreToolUse hook under com.github.copilot/. It enforces only in a client that both reads that namespace AND tells the hook where the package lives. A client that exports no plugin-root variable (VS Code's agent-plugin format exports none) runs the hook, which then exits 0 and checks nothing; a root that is set but lacks the bundled hook exits 2 and refuses the call. A client that ignores the namespace gets this text only. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
