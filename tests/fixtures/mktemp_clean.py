"""Fixture: safe temporary file creation (PATH003 must stay silent).

mkstemp() and NamedTemporaryFile() create the file atomically with O_EXCL,
so the name cannot be squatted by a symlink race.
"""
import os
import tempfile


def save_report(data):
    fd, path = tempfile.mkstemp()
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(data)
    finally:
        os.unlink(path)
    return path


def save_named(data):
    with tempfile.NamedTemporaryFile("w", delete=False) as fh:
        fh.write(data)
        return fh.name
