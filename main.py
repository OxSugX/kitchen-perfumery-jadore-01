#!/usr/bin/env python3
"""kitchen-perfumery-jadore-01: write the one entry line to entry.txt.

Deterministic, stdlib-only, no network, no input read. Gate:
entry.txt UTF-8, 1 to 900 characters, one line.
"""

import os

ENTRY = "For one 10 ml bottle: base first - 2 drops vanilla, 1 drop cedarwood, 1 drop blackberry fragrance oil in 8 ml perfumer's alcohol. Heart next - 3 drops jasmine, 2 drops rose, 1 drop tuberose, 1 drop violet. Top last - 2 drops pear, 1 drop melon, 1 drop peach, 2 drops mandarin, 1 drop bergamot, 1 drop magnolia. Shake gently, macerate 14 days in a dark cupboard, shaking daily. Patch-test one drop on the inner elbow for 24 hours before wearing; inspired by public notes, not the original formula."
LIMIT = 900


def main() -> None:
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over {LIMIT}"
    assert ENTRY.isascii()
    assert "http" not in ENTRY and "#" not in ENTRY  # plain text only
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").rstrip("/") or "/"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        if out_dir != "/output":
            os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
