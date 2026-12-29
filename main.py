# SPDX-License-Identifier: MIT
"""One-Line Recipe for the Perfect Pancakes.

Writes the single-line recipe to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR if set, else /output if it exists, else the
current working directory. Standard library only.
"""

import os
import sys
import tempfile

LINE = (
    "Mix 200g flour:240ml buttermilk 5:6, 2tsp baking powder, "
    "½tsp soda, 1tbsp sugar, ½tsp salt & 1 yolk, lumpy; rest 10min, "
    "fold in whipped white, fry medium-low till bubbles pop & "
    "edges set, flip once."
)


def validate(line: str) -> None:
    """Raise ValueError unless line is a single line of 1-200 chars."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    for ch in line:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not survive a UTF-8 round-trip")
    # Exactly one sentence: a single full stop, at the very end, and no
    # other sentence terminators anywhere in the line.
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be one sentence ending in a single '.'")
    if any(mark in line for mark in "!?"):
        raise ValueError("line must be one sentence (no '!' or '?' terminators)")
    # Every element the brief requires must survive future edits:
    # flour:liquid ratio, leavening, resting, pan heat, bubble cue, trick.
    required = (
        "200g flour:240ml buttermilk 5:6",  # ratio
        "baking powder",  # leavening
        "soda",  # leavening, activated by buttermilk
        "rest 10min",  # resting time
        "medium-low",  # pan heat
        "bubbles pop",  # flip cue
        "whipped white",  # memorable trick
    )
    missing = [token for token in required if token not in line]
    if missing:
        raise ValueError(f"line is missing required elements: {missing}")


def output_path() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(".", "entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    payload = LINE + "\n"
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(path, "r", encoding="utf-8") as fh:
        read_back = fh.read()
    if read_back != payload:
        raise IOError(f"read-back mismatch for {path}: {read_back!r} != {payload!r}")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
