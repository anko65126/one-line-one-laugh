"""Entry program for 'One Line, One Laugh'.

The whole entry is one line, under 140 characters: my password
manager asks me for therapy, because it remembers everything I
forgot — including why I changed it. The joke flips the usual
complaint about forgetting passwords: the tool that remembers them
all is the one that needs help coping. The program asserts the
140-character cap before writing, so the gate can never fail on length.
"""

import sys
from pathlib import Path

LINE = "My password manager asked me for therapy. It remembers everything I forgot, including why I changed it."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
