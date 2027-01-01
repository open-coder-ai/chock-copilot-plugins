# chock: the members of this plugin that carry the same code run it from one copy, checked against its sha256.
def _chock_shared():
    import hashlib
    import os
    import sys

    here = os.path.dirname(os.path.realpath(__file__))
    path = os.path.normpath(os.path.join(here, *[os.pardir] * 2, "chock_shared", "8daf5b8ec13507290a7cd6b869fb5d5c65330959e2b3cdbc2942dc6cc2b7b34d.py"))
    try:
        with open(path, "rb") as handle:
            source = handle.read().replace(b"\r\n", b"\n")
        why = None if hashlib.sha256(source).hexdigest() == "8daf5b8ec13507290a7cd6b869fb5d5c65330959e2b3cdbc2942dc6cc2b7b34d" else "its sha256 is not the one pinned here"
    except OSError as exc:
        why = exc.strerror or type(exc).__name__
    if why:
        sys.stderr.write("chock: the shared file %s cannot be run (%s), so this check refuses. " % (path, why))
        sys.stderr.write("Reinstall the plugin.\n")
        raise SystemExit(1)
    return compile(source, path, "exec")


exec(_chock_shared(), globals())
