---
name: block-secret-store-reads
description: "Best-effort guard against an agent reading credentials from the shell: cat, cp, Copy-Item or tar on ~/.ssh, ~/.aws, agent CLI dirs, browser DBs, wallets, .env, key files. Also token and secret-manager printers (gh, aws, gcloud, az, vault) and cloud metadata credential paths. Asks on env dumps, compose config, terraform output, heroku config. Misses: scripts, unresolved variables, xargs lists, $(...) results, pipeline copies, other secret tools, metadata reached by DNS name, proxy or SDK."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Block Reading Stored Credentials

Best-effort guard against an agent reading credentials from the shell: cat, cp, Copy-Item or tar on ~/.ssh, ~/.aws, agent CLI dirs, browser DBs, wallets, .env, key files. Also token and secret-manager printers (gh, aws, gcloud, az, vault) and cloud metadata credential paths. Asks on env dumps, compose config, terraform output, heroku config. Misses: scripts, unresolved variables, xargs lists, $(...) results, pipeline copies, other secret tools, metadata reached by DNS name, proxy or SDK.

```
never(read|print): stores(~/.ssh(not_*.pub)|~/.aws|~/.npmrc|~/.netrc|~/.kube|~/.gnupg|agent_cli_dirs|browser_dbs|wallets|.env(not_.env.example)|.dev.vars|master.key|*.tfstate)|tokens(gh_auth|aws_sts|git_credential)|secret_manager_values|metadata_creds(169.254.*|fd00:ec2::254|metadata.google.internal), via(reader|copy|archive|<|interpreter|curl)
ask: env|printenv|set|export_-p|Env:|compose_config|tf_output|heroku_config  # if(value_needed): ask_person_for_that_value
```

This package ships a PreToolUse hook under com.github.copilot/. It enforces only in a client that both reads that namespace AND tells the hook where the package lives. A client that exports no plugin-root variable (VS Code's agent-plugin format exports none) runs the hook, which then exits 0 and checks nothing; a root that is set but lacks the bundled hook exits 2 and refuses the call. A client that ignores the namespace gets this text only. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
