"""Easiest bounty v3 (Akun 1): write exactly one coined word to entry.txt.

Word: Snoozefluencer (14 chars) — snooze + influencer: someone whose
whole influence empire runs from bed, half asleep, one eye open.
One word, one breath, no explanation: it lands because everyone knows
this person. Stdlib only.

Revision: entry now goes through write_entry(), which validates the
word, writes the file, then reads it back and compares bytes so a
truncated or mangled write can never pass silently.
"""

import os

WORD = "Snoozefluencer"
GATE_MIN, GATE_MAX = 1, 280


def write_entry(word, out_dir):
    if not word or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not GATE_MIN <= len(word) <= GATE_MAX:
        raise ValueError("entry over the gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(word)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != word.encode("utf-8"):
        raise ValueError("read-back mismatch")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(WORD, out_dir)


if __name__ == "__main__":
    main()
