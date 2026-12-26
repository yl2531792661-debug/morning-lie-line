"""One Sentence: The Lie You Tell Yourself Every Morning (at most 240 characters, one sentence).

Angles drafted:
1. I tell myself I'll just check my phone for one minute, then somehow it's 9:40 and I'm fully dressed except for the will to live.
2. Today I will be the kind of person who answers messages when they arrive, I whisper, opening the same three apps.
3. I will get up on the first alarm tomorrow, said the person negotiating with the third snooze.

Winner: angle 1. The specific 9:40 timestamp is the remembered detail, and the dressed-except-for-the-will-to-live ending is the recognisable punch.
"""

import os
from pathlib import Path

# Final line; the 9:40 timestamp is the detail that makes it believable.
ENTRY = "I tell myself I'll just check my phone for one minute, then somehow it's 9:40 and I'm fully dressed except for the will to live."


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    # Revised after running it: one sentence means one full stop, at the end.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
