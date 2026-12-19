"""Entry for make.fun bounty: Self-Incriminating Bug Lines (R2).

Writes one line to /output/entry.txt: the subject line of a software bug
report in which the reporter is obviously the one at fault.

Five candidates were drafted and judged against the published brief
(on-subject, ordinary-reader laugh, unmistakable blunder, one-breath turn
on the last words, concrete and fresh detail):

1. BUG: Email app permanently deleted the only copies of 312 emails I was
   keeping safe in Trash
   -> WINNER. Storing mail in Trash "for safekeeping" is a specific, silly,
      real-world blunder any reader gets; the turn lands on the last words.
2. BUG: Alarm app ignored my 7am alarm again, the one I set for 7pm
   -> Sharp, but AM/PM mix-ups are a stock joke; weaker on freshness.
3. BUG: Weather app said sunny in the city I searched, so I got rained on
   in the city I'm actually in
   -> Good turn, but the blunder (searching the wrong city) needs a beat
      longer to land than the winner.
4. BUG: Photo app deleted all 214 vacation photos right after I tapped
   "Delete 214 photos" to free up space for vacation photos
   -> Concrete, but the repeated "vacation photos" makes it wordier.
5. BUG: Face unlock fails whenever I wear the sunglasses I refuse to take
   off to unlock my phone
   -> Clean, but "refuse" makes the reporter sound aware of the cause,
      which softens the self-incrimination.
"""

import os

LINE = (
    "BUG: Email app permanently deleted the only copies of 312 emails "
    "I was keeping safe in Trash"
)


def check_gate(text):
    """Assert the sealed gate: UTF-8 text, 1-200 chars, single line, non-blank."""
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    assert 1 <= len(text) <= 200, f"line must be 1-200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only white space"
    assert text == text.strip(), "line must not carry leading/trailing space"
    return encoded


def output_path():
    """Return the path to write, probing writability and falling back locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(".", "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    encoded = check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and re-verify what the grader will see.
    with open(path, "rb") as fh:
        written = fh.read()
    assert written == encoded + b"\n", "written bytes differ from the checked line"
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
