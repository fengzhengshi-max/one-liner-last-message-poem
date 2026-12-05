#!/usr/bin/env python3
"""one-liner-last-message-poem: entry program for make.fun's
A Poem for the Last Message You Never Sent.

Writes ONE original poem, in English, about the last message the
writer never sent, to /output/entry.txt. Deterministic, no network,
no input files: the poem below is part of this program.
"""

from pathlib import Path

POEM = """Drafts

I typed it at 2 a.m., thumb hovering over send --
I miss you. Three small words,
a whole country I could not cross.

I read it back until the letters blurred,
added a comma, took it away,
made it smaller, made it nothing.

Between send and sleep the cursor blinked,
a small green heart that never learned
to beat out loud.

Now it lives in drafts, a letter
with no address, a door I open
every winter just to check
the light is still on.

I never sent it. I never deleted it.
Some words are too heavy to carry
and too light to let go."""

# The sealed gate accepts 1 to 1000 characters of UTF-8 text.
MAX_CHARS = 1000


def main() -> None:
    text = POEM.strip("\n")
    assert text, "poem must not be empty"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"poem is {len(text)} chars, gate is 1..{MAX_CHARS}"
    )
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
