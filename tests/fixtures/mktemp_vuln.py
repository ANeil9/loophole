"""Fixture: predictable temporary file name (PATH003).

tempfile.mktemp() returns a name without creating the file, so the path
can be won by a symlink race. This file must never be executed.
"""
import tempfile


def save_report(data):
    path = tempfile.mktemp()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(data)
    return path


def save_report_short(data):
    from tempfile import mktemp

    path = mktemp()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(data)
    return path
