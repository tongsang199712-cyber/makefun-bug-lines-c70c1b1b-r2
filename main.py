"""Entry for make.fun bounty: Self-Incriminating Bug Lines (R2).

Writes exactly one line to /output/entry.txt: a software bug-report subject
in which the reporter blames the app while plainly revealing their own fault.

Self-incriminating structure of the winning line
------------------------------------------------
The line is built as a three-part turn that stays readable in one breath:

* Bug-report framing: it opens with ``BUG:`` and accuses the email app of a
  destructive action ("permanently deleted"), so at first it sounds like a
  genuine product failure.
* Concrete stakes: the loss is pinned to "the only copies of 312 emails".
  The specific count (312, not a round "hundreds") makes the loss feel real
  and irreplaceable, and "only copies" rules out any backup the reader might
  assume exists.
* Fault landing on the last word: the closing phrase "I was keeping safe in
  Trash" reverses the accusation. The reporter was using Trash -- the folder
  whose whole purpose is eventual permanent deletion -- as a safekeeping
  vault. The blunder is entirely the reporter's, the app behaved as designed,
  and the turn lands on the final word, "Trash", with no extra explanation
  needed.

That last-word landing is why this candidate beat four alternatives drafted
against the same brief (on-subject, ordinary-reader laugh, unmistakable
blunder, one-breath turn, concrete fresh detail):

1. BUG: Email app permanently deleted the only copies of 312 emails I was
   keeping safe in Trash
   -> WINNER. Trash-as-vault is a specific, silly, real-world blunder any
      reader gets instantly; the fault lands on the final word.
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
    """Assert the sealed gate plus this entry's structural invariants.

    Sealed gate (from the kit): UTF-8 text, 1-200 characters, a single
    line, and non-blank. Structural invariants guard the joke itself so a
    future edit cannot silently weaken it: the line must keep its
    bug-report framing, its concrete email count, and its last-word turn.
    """
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8

    # --- Sealed gate ---
    assert 1 <= len(text) <= 200, f"line must be 1-200 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only white space"
    assert text == text.strip(), "line must not carry leading/trailing space"
    assert "  " not in text, "line must not contain double spaces"

    # --- Bug-report framing ---
    assert text.startswith("BUG: "), "line must open as a bug report ('BUG: ')"

    # --- Self-incriminating turn lands on the last word ---
    assert text.endswith("Trash"), "fault must land on the final word 'Trash'"
    assert "keeping safe in Trash" in text, (
        "line must keep the Trash-as-vault blunder phrase"
    )

    # --- Concrete stakes: a specific, non-round count of lost emails ---
    assert "312 emails" in text, "line must name the concrete count '312 emails'"
    assert "only copies" in text, "line must keep 'only copies' (no backup exists)"

    return encoded


def resolve_entry_path():
    """Return the entry.txt path, preferring the grader's output directory.

    The kit expects the deliverable at /output/entry.txt (or under
    MAKEFUN_OUTPUT_DIR when set). Probe that directory for writability
    first; if it is unavailable (e.g. a local dry run without /output),
    fall back to ./output/entry.txt so the program still runs cleanly.
    """
    preferred_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred_dir, exist_ok=True)
        probe_path = os.path.join(preferred_dir, ".write_probe")
        with open(probe_path, "w", encoding="utf-8") as probe_file:
            probe_file.write("ok")
        os.remove(probe_path)
        return os.path.join(preferred_dir, "entry.txt")
    except OSError:
        local_fallback_dir = os.path.join(".", "output")
        os.makedirs(local_fallback_dir, exist_ok=True)
        return os.path.join(local_fallback_dir, "entry.txt")


def main():
    # Validate before writing: a line that fails the gate never reaches disk.
    checked_bytes = check_gate(LINE)
    entry_path = resolve_entry_path()

    # Write the single line with a trailing newline, as the kit specifies.
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(LINE + "\n")

    # Read back and re-verify the exact bytes the grader will see, so a
    # partial or transcoded write is caught here rather than at grading.
    with open(entry_path, "rb") as entry_file:
        written_bytes = entry_file.read()
    assert written_bytes == checked_bytes + b"\n", (
        "written bytes differ from the checked line"
    )

    print(f"Wrote {len(LINE)} characters to {entry_path}")
    print(LINE)


if __name__ == "__main__":
    main()
