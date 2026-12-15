---
name: block-pip-system-override
description: "Best-effort guard: refuses pip's system-packages override and pip run as root. It refuses --break-system-packages on pip, pip3, python -m pip, py -m pip and uv pip, PIP_/UV_BREAK_SYSTEM_PACKAGES set truthy, pip config set or a pip.conf/pip.ini write of it, and sudo, doas or pkexec pip install or uninstall. Allows virtualenvs, --user, venv, pipx, uv pip --system, apt, download, --dry-run. Misses: su -c, scripts, aliases, outside variables, CI. A sudo on a venv's own pip is refused. No waiver."
metadata:
  chock.artifact: rule
  chock.enforcement: advise
  chock.hooks: com.github.copilot/hooks/hooks.json
---

# Block Pip System Override

Best-effort guard: refuses pip's system-packages override and pip run as root. It refuses --break-system-packages on pip, pip3, python -m pip, py -m pip and uv pip, PIP_/UV_BREAK_SYSTEM_PACKAGES set truthy, pip config set or a pip.conf/pip.ini write of it, and sudo, doas or pkexec pip install or uninstall. Allows virtualenvs, --user, venv, pipx, uv pip --system, apt, download, --dry-run. Misses: su -c, scripts, aliases, outside variables, CI. A sudo on a venv's own pip is refused. No waiver.

```
never(pip(install|uninstall) via pip|pip3|python_-m_pip|py_-m_pip|uv_pip): --break-system-packages|PIP_BREAK_SYSTEM_PACKAGES=truthy|UV_BREAK_SYSTEM_PACKAGES=truthy|config_set(break-system-packages)|write(pip.conf|pip.ini: break-system-packages); never: sudo|doas|pkexec pip(install|uninstall)
allow: virtualenv|pip_--user|python_-m_venv|pipx|uv_pip_--system|sudo_apt_python3-pkg|pip_download|pip_--dry-run; on_refusal: venv(python -m venv .venv)|pipx|--user; ask_person  # no waiver
```

This package ships a PreToolUse hook under com.github.copilot/. It enforces only in a client that both reads that namespace AND tells the hook where the package lives. A client that exports no plugin-root variable (VS Code's agent-plugin format exports none) runs the hook, which then exits 0 and checks nothing; a root that is set but lacks the bundled hook exits 2 and refuses the call. A client that ignores the namespace gets this text only. Repo-wide enforcement across every commit and in CI still needs `chock sync`. See https://github.com/open-coder-ai/chock
