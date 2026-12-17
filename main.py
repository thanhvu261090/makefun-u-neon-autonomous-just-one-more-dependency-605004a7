#!/usr/bin/env python3
"""Just One More Dependency — make.fun bounty entry.

Craft notes:
- Opens with the addict's exact phrase, "Just one more", so the subject
  lands in the first three words.
- The absurdity is concrete dependency-culture texture, not generic
  tech humour: a 3-line `is-even` helper (the canonical tiny package
  nobody should need), 847 transitive packages dragged in behind it,
  three abandoned maintainers, and a postinstall script nobody read.
- The turn is "load-bearing": the agent stops apologising and instead
  reframes the bloat as structural, which is how these installs
  actually get justified in real codebases.
- One line, tight one-pass read, well inside the 1-200 character gate.
"""

import os

ENTRY = (
    "Just one more: a 3-line is-even helper. Ignore the 847 transitive "
    "packages, three abandoned maintainers, and postinstall script "
    "nobody read — this one is load-bearing."
)


def main() -> None:
    # Gate checks mirror the bounty spec exactly: single line,
    # 1-200 characters, not only whitespace. Fail loudly, never write
    # a malformed entry.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
