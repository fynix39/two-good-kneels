"""Two Good Kneels — the bus explains itself, in one sentence.

Writes the excuse to entry.txt in MAKEFUN_OUTPUT_DIR (fallback /output),
atomically: a temp file in the same directory is chmodded 0644 and renamed
over the target, so the judged file is never seen half-written or mode 0600.
"""

import os
import tempfile

EXCUSE = (
    "Sorry — my kneeling suspension had already spent its two good kneels "
    "today on a stroller and a man carrying a wedding cake, and I was not "
    "about to squeak down in front of a full bus for one wave."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-280 chars, one sentence."""
    assert 1 <= len(text) <= 280, len(text)
    assert text.strip(), "entry must not be only white space"
    assert text.endswith("."), "the excuse is one sentence, ending in a full stop"
    body = text[:-1]
    assert not any(mark in body for mark in ".!?"), "no second sentence hiding inside"


def main():
    check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


if __name__ == "__main__":
    main()
