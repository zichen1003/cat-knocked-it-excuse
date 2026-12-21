#!/usr/bin/env python3
"""Write the cat's one-line excuse to /output/entry.txt (fallback ./entry.txt)."""

import os
import tempfile

LINE = (
    "I didn't knock your mug off — I demoted it to the floor "
    "for spending three weeks looking down on me and still expecting a refill."
)


def write_entry() -> str:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip() and LINE
    # The excuse must stay in the cat's unrepentant voice: first person,
    # no apology sneaking in.
    assert LINE.startswith("I ") and "sorry" not in LINE.lower()

    out_dir = "/output" if os.path.isdir("/output") and os.access("/output", os.W_OK) else "."
    target = os.path.join(out_dir, "entry.txt")

    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise

    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE
    assert not written.endswith("\n")
    assert 1 <= len(written) <= 280
    return target


if __name__ == "__main__":
    write_entry()
    print(LINE)
