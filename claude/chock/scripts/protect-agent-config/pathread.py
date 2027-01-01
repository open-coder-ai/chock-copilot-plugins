# chock: the members of this plugin that carry the same code run it from one copy, checked against its sha256.
def _chock_shared():
    import hashlib
    import os
    import sys

    here = os.path.dirname(os.path.realpath(__file__))
    path = os.path.normpath(os.path.join(here, *[os.pardir] * 1, "chock_shared", "711b9fa80d2a06883ed53ffad822619783878b480a4cad066140a213c7ee13d9.py"))
    try:
        with open(path, "rb") as handle:
            source = handle.read().replace(b"\r\n", b"\n")
        why = None if hashlib.sha256(source).hexdigest() == "711b9fa80d2a06883ed53ffad822619783878b480a4cad066140a213c7ee13d9" else "its sha256 is not the one pinned here"
    except OSError as exc:
        why = exc.strerror or type(exc).__name__
    if why:
        sys.stderr.write("chock: the shared file %s cannot be run (%s), so this check refuses. " % (path, why))
        sys.stderr.write("Reinstall the plugin.\n")
        raise SystemExit(1)
    return compile(source, path, "exec")


exec(_chock_shared(), globals())
