"""Fails when README.md loses the note about a stranger's code. Run: python3 .github/check_readme.py"""

import pathlib
import sys

NOTE = """\
> **Is it a stranger's code?** Take care before you use this plugin on it. Code you don't know can hold text and files made to trick tools and AI agents, not only people. Chock's own checks read commands and files and are built not to run them, but they stop many dangerous actions, not all of them. A policy from somebody else can bring its own scripts, which run with your rights: read it before you add it.
>
> - Know where the code comes from and what it is, before you start.
> - Open it in a throwaway place, such as a container or a cloud session, not beside your own files and keys.
> - Keep this plugin up to date.
"""

readme = pathlib.Path(__file__).resolve().parent.parent / "README.md"
if NOTE not in readme.read_text(encoding="utf-8"):
    sys.exit("README.md: the note \"Is it a stranger's code?\" or one of its three points is missing or changed.")
print("README.md: the note is there.")
