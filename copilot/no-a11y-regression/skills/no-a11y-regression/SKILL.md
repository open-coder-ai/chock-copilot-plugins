---
name: no-a11y-regression
description: "trigger: remediating accessibility, editing markup, emptying or removing an alt, aria-label, label or lang that an element already had, deleting a flagged element. avoid: breaking a requirement the previous revision met; interrupting a correct fix. Misses: a name lost in a move to another file, weak names (these warn), Thymeleaf th:attr, constant JSX expressions, a wrapper name shared by two inputs, Tooltip props read as a name, elements with no id or data-testid (they cannot be waived), a renamed file's waiver path, and file types it does not read (ERB, JSP, MDX, Jinja, Twig, Liquid, Razor, Lit, Pug); full list: known_misses in data/element_requirements.json. Not production-grade: caught 36 of 51 regressions and refused 3 of 58 correct changes (1 of 4 probes) on the 154 pairs of the 2026-11-15 hardening review, measured 2026-11-29; the 3 and the 1 pass with a waiver. A person records an intended change in .chock/a11y-waivers.json, in their own commit; an agent never writes it."
metadata:
  chock.artifact: rule
  chock.enforcement: block
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Keep Accessibility From Regressing

trigger: remediating accessibility, editing markup, emptying or removing an alt, aria-label, label or lang that an element already had, deleting a flagged element. avoid: breaking a requirement the previous revision met; interrupting a correct fix. Misses: a name lost in a move to another file, weak names (these warn), Thymeleaf th:attr, constant JSX expressions, a wrapper name shared by two inputs, Tooltip props read as a name, elements with no id or data-testid (they cannot be waived), a renamed file's waiver path, and file types it does not read (ERB, JSP, MDX, Jinja, Twig, Liquid, Razor, Lit, Pug); full list: known_misses in data/element_requirements.json. Not production-grade: caught 36 of 51 regressions and refused 3 of 58 correct changes (1 of 4 probes) on the 154 pairs of the 2026-11-15 hardening review, measured 2026-11-29; the 3 and the 1 pass with a waiver. A person records an intended change in .chock/a11y-waivers.json, in their own commit; an agent never writes it.

```
never(break): name|lang an element already had -- remove, empty(alt=""), aria-hidden, role=presentation|none; never(resolve_violation_by): delete(element)
on(name_added): record, never_ask; alt="" asserts decorative and only its author may retract a description; present -> present (reworded label) is a copy decision, stay silent
```

This policy is enforced in this client by the Stop hook installed with the plugin: the write itself is not judged here, because the client records no write-tool vocabulary, and what the turn left on disk is judged at its end instead. Subject to the fail conditions stated in the plugin description. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
