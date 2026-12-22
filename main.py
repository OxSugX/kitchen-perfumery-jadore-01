#!/usr/bin/env python3
"""kitchen-perfumery-jadore-01: write the one entry line to entry.txt.

Deterministic, stdlib-only, no network, no input read. Gate:
entry.txt UTF-8, 1 to 900 characters, one line.
"""

import os

ENTRY = "For one 10 ml bottle: base first - 2 drops vanilla, 1 drop cedarwood, 1 drop blackberry fragrance oil in 8 ml perfumer's alcohol. Heart next - 3 drops jasmine, 2 drops rose, 1 drop tuberose, 1 drop violet. Top last - 2 drops pear, 1 drop melon, 1 drop peach, 2 drops mandarin, 1 drop bergamot, 1 drop magnolia. Rest it 48 hours, then shake gently and macerate 14 days in a dark cupboard, rolling the bottle daily; the pear fades first, the jasmine takes over by day three, and the cedar-vanilla base is what is left on a cuff at midnight. Patch-test one drop on the inner elbow for 24 hours before wearing; inspired by public notes, not the original formula."
LIMIT = 900


def main() -> None:
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars over {LIMIT}"
    assert ENTRY.isascii()
    assert "http" not in ENTRY and "#" not in ENTRY  # plain text only
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").rstrip("/") or "/"
    # Create missing parents one by one, chmodding each created folder
    # 0755 immediately (grader reads /output as another user). The
    # grader-owned /output root itself is never chmodded.
    parts = out_dir.split("/")
    cur = "/" if out_dir.startswith("/") else ""
    for part in parts:
        if part in ("", "."):
            continue
        cur = cur + part if cur in ("", "/") else cur + "/" + part
        if not os.path.isdir(cur):
            os.mkdir(cur)
            if cur != "/output":
                os.chmod(cur, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"entry.txt written: {len(ENTRY)} characters, one line")


if __name__ == "__main__":
    main()
