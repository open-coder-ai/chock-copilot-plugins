---
name: customize-guardrails
description: Show which guardrails of the chock bundle are on or off, turn on the ones a person asks for with the add-only helper, and give the exact command a person runs to turn one off. Use for "customize guardrails", "turn on the chock recommended set", "turn on <policy>", "turn off <policy>", "which guardrails are on", and "why was this refused" after a command or write was refused.
---

# Customize guardrails (chock)

This plugin is the chock bundle `chock`. **Every member below is off until a choice file says `on`.** The files
are `.chock/guardrails.json` in a repository (commit it for a team's choice) and `~/.chock/guardrails.json` for the
person. They are added together, with the repository's copy at HEAD. A file is plain JSON, and a person may write it
by hand: `{"version": 1, "bundles": {"chock": {"<policy-id>": "on"}}}`.

A removal applies to sessions started afterwards, and in a repository only once committed: a session already running,
resumed ones included, keeps what it saw on. An invalid file turns on the recommended set plus whatever was chosen. This is not a security boundary against an agent running as the
person.

## When a guard refused something

The refusal names the policy. Before acting, search `references/policies.md` beside this file for `## <policy-id>` and
read that section: what the policy checks and what to do instead. A file it names is quoted there under `### File`.
A policy with a skill of its own keeps its words there.
Do not retry the same step another way, and do not turn the policy off to get past it: that is the person's choice
(step 3 below).

## Members

| Policy | What it does in this agent once on | Recommended |
|---|---|---|
| `scan-secrets` | production; asks: asks on an agent's file writes and at turn end | yes |
| `block-secret-store-reads` | production; blocks: refuses a matched shell command before it runs | yes |
| `protect-test-integrity` | production; blocks: blocks on an agent's file writes and at turn end | yes |
| `block-no-verify` | production; blocks: refuses a matched shell command before it runs | yes |
| `protect-main-branch` | production; advisory: advisory only. It is skill text, and nothing stops a violation |  |
| `protect-ci-workflows` | production; asks: refuses a matched shell command before it runs. Asks on an agent's file writes and at turn end | yes |
| `pin-github-actions` | production; blocks: blocks on an agent's file writes and at turn end | yes |
| `block-destructive-commands` | production; blocks: refuses a matched shell command before it runs | yes |
| `protect-agent-config` | production; blocks: refuses a matched shell command before it runs. Blocks on an agent's file writes and at turn end | yes |
| `agent-devenv-autoexec` | draft; blocks: blocks on an agent's file writes and at turn end | yes |
| `verify-dependency-exists` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `lockfile-integrity` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `compromised-package-ioc` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `registry-config` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `package-lifecycle-scripts` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `block-unpinned-agent-components` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `agent-permissions-scan` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `block-invisible-unicode` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `protect-commit-privacy` | production; blocks: refuses a matched shell command before it runs |  |
| `block-persistence-shapes` | production; blocks: refuses a matched shell command before it runs |  |
| `ask-credential-switching` | production; blocks: refuses a matched shell command before it runs |  |
| `block-unguarded-agent-spawn` | production; blocks: refuses a matched shell command before it runs |  |
| `block-unapproved-egress` | production; blocks: refuses a matched shell command before it runs |  |
| `block-curl-pipe-sh` | production; blocks: refuses a matched shell command before it runs |  |
| `task-scope` | draft; blocks: refuses a matched shell command before it runs. Blocks on an agent's file writes and at turn end |  |
| `limit-diff-size` | draft; advisory: advisory only. It is skill text, and nothing stops a violation |  |
| `block-test-skips` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `scan-suppression-markers` | draft; asks: asks on an agent's file writes and at turn end |  |
| `guard-deletion` | draft; blocks: blocks on an agent's file writes and at turn end |  |
| `scan-secrets-prompt` | draft; advisory: advisory only. It is skill text, and nothing stops a violation |  |
| `scan-secret-files` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `scan-secrets-entropy` | production; asks: asks on an agent's file writes and at turn end |  |
| `block-hook-bypass-in-files` | production; blocks: blocks on an agent's file writes and at turn end |  |
| `ask-uncommitted-deletes` | draft; blocks: refuses a matched shell command before it runs |  |
| `block-commit-trailers` | draft; advisory: advisory only. It is skill text, and nothing stops a violation |  |
| `block-wildcard-agent-permissions` | production; blocks: blocks on an agent's file writes and at turn end |  |

The self-protection that refuses an agent's write to the choice files is built in and is not a member: it is always on.

## Procedure

When the person first asks about chock, tell them which guardrails are on, also when none is.

1. Show the current state: run `chock bundle status` (it only reads), or read both choice files. Show every member
   with its state and the label above. The session start also lists what is on.
2. Turning on, when the person asks for it, run this plugin's `scripts/chock_on.py`, which can only add `on` entries:
   - `python3 <plugin>/scripts/chock_on.py <policy-id> [<policy-id>...]`, or `--recommended` for the recommended set;
   - add `--scope repo` only when the person wants the team's file in this repository.
   It leaves an existing `off` entry alone: a person turns that one on with `chock bundle on <policy-id>`. It refuses
   while an older chock plugin is installed: give the person that command instead.
3. Turning off: print the exact command for the person to run in their own shell, one per member, and stop there:
   `chock bundle off <policy-id> --bundle chock` (add `--scope user` for their own file). Removing the entry by
   hand does the same. Say that a member stays on while another file, or HEAD's copy, still turns it on.
4. If a turn end is refused because a choice "was removed or cannot be read", tell the person which one. Do not repair
   the file yourself.

## Never

- Never write, edit, move, copy, link or delete `.chock/guardrails.json` or `~/.chock/guardrails.json`, or anything
  under `.chock/state/`, yourself: the helper is the only way you change a choice, and it only adds.
- Never run `chock bundle on`, `chock bundle off` or `chock bundle status --adopt`, even when asked: the built-in
  guard refuses it.
- Never put a pattern, path or rule in the file: it holds `on` or `off` per policy and nothing else.
- Never turn a member on that the person did not ask for, and never decide which one to turn off; show the rows and let
  them choose.
