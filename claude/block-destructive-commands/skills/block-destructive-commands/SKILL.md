---
name: block-destructive-commands
description: "Best-effort, on parsed commands. Its table is shared with rtk-dangerous-actions-blocker. Blocks rm -r of root, home, abs paths, .git (not /tmp/name or cache finds), chmod -R of system dirs, dd, mkfs, format, lockouts, force/delete/mirror push, history rewrites, checkout -f, switch --discard, IaC/cloud/DB drops. Asks: unlisted rm -rf, DB/stack wipes, truncate/shred/rsync/Remove-Item on uncommitted files, kubectl delete one, stash drop, auto-approve, drain, prunes, API deletes. Dry runs pass. Pre-push: ff only."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: hooks/hooks.json
---

# Block Destructive Commands

Best-effort, on parsed commands. Its table is shared with rtk-dangerous-actions-blocker. Blocks rm -r of root, home, abs paths, .git (not /tmp/name or cache finds), chmod -R of system dirs, dd, mkfs, format, lockouts, force/delete/mirror push, history rewrites, checkout -f, switch --discard, IaC/cloud/DB drops. Asks: unlisted rm -rf, DB/stack wipes, truncate/shred/rsync/Remove-Item on uncommitted files, kubectl delete one, stash drop, auto-approve, drain, prunes, API deletes. Dry runs pass. Pre-push: ff only.

```
block: rm|mv|chmod|chown_-R(root|home|sys),rm_-rf(abs|.|.git),dd|mkfs|format|wipefs|shred,lockout,git(push_-f|+ref|-d|--mirror,reset_--hard,clean_-f,checkout_-f|.,restore_.,switch_--discard,history),iac_destroy,cloud|k8s|helm_delete,sql_drop
ask: rm_-rf(unlisted),db|stack_wipe,truncate|shred|rsync|Remove-Item(uncommitted),kubectl_delete(1),lease_bare,stash_drop,branch_-D,auto-approve,drain,prune,api_DELETE;pass: dry_run,/tmp/name,cache_find;push: ff_only
```

This policy is enforced in this client by a PreToolUse hook installed with the plugin, subject to the fail conditions stated in the plugin description. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
