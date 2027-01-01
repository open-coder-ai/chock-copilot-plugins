# chock: the members of this plugin that carry the same code run it from one copy, checked against its sha256.
def _chock_shared():
    import hashlib
    import os
    import sys

    here = os.path.dirname(os.path.realpath(__file__))
    path = os.path.normpath(os.path.join(here, *[os.pardir] * 3, "chock_shared", "a19b2df7efdd30e7bcc7ad96c6f82d43b972fd96172a819a04f218cdf9129b1e.py"))
    try:
        with open(path, "rb") as handle:
            source = handle.read().replace(b"\r\n", b"\n")
        why = None if hashlib.sha256(source).hexdigest() == "a19b2df7efdd30e7bcc7ad96c6f82d43b972fd96172a819a04f218cdf9129b1e" else "its sha256 is not the one pinned here"
    except OSError as exc:
        why = exc.strerror or type(exc).__name__
    if why:
        sys.stderr.write("chock: the shared file %s cannot be run (%s), so this check refuses. " % (path, why))
        sys.stderr.write("Reinstall the plugin.\n")
        raise SystemExit(1)
    return compile(source, path, "exec")


exec(_chock_shared(), globals())
