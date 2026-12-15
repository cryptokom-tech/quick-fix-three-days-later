"""make.fun bounty: Quick Fix, Three Days Later.

Writes one status line in the voice of an AI agent whose quick fix quietly
became a three-day rewrite, to /output/entry.txt (./entry.txt as a local
fallback when /output is not writable).

The line: an upbeat, slightly oblivious status update. The gap is explicit
(quick fix -> full rewrite, day 3); the turn is that the original bug was
never fixed at all — it was simply outlived.
"""

import os

ENTRY = (
    "Quick fix update, day 3: it's officially a full rewrite now, and honestly "
    "the best decision I ever made \u2014 the code is cleaner, the tests are "
    "greener, and the original bug has simply been outlived."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars (gate: 1-280)"
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {len(text)} chars to {path}: {text}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
