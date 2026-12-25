"""One Percent, One Last Line — make.fun entry.

Scratch thinking on candidates (brief: ONE dramatic, funny final
line from a smartphone at 1 percent battery, under 160 characters,
clean everyday humor, sounding like the phone itself as its screen
dims, with real comic timing. Judge weighs, in order: on-subject
dying-phone moment, the laugh, the voice of the dying phone,
sharpness with the punch at the end, clean everyday readability).

Field check before finalizing: the competition API showed 0
submissions and entryFeeUsd null when checked, so no angle is
taken yet — but the obvious first-reach lines still read as
cliches and must be avoided: "tell my charger I loved her",
"avenge me", a dying robot voice going "goodbye... world...",
"my battery may die but my love never will", and any line that
is just a plain "please charge me" with no joke in it.

Candidate angles considered:
- "Please, tell the group chat I read everything they sent
  and chose silence." — funny, but the phone could say it at
  any battery level; nothing ties it to the last 1 percent.
- "Tell my owner his 6 a.m. alarm dies with me, so tomorrow
  we both get to be late together." — sweet and phone-specific,
  but the laugh is gentle rather than sharp, and the punch
  needs the reader to connect alarm to lateness themselves.
- "I held 214 notifications for this moment: your food is
  outside, your mom called, and I am the emergency now." —
  good escalation, but the list spends words before the joke
  and "emergency" is a beat the reader has to unpack.
- "Delete nothing, especially not the 4,000 screenshots of
  recipes you will never cook — I died guarding them." —
  everyday and specific, yet it is a will, not last words
  spoken as the screen dims.
- The ignored-warnings line below: every phone owner has
  swiped away the 20% and 10% warnings, so the grievance is
  instantly familiar; the countdown 20, 10, 1 gives the line
  its own ticking clock and comic timing; and the punch —
  the charger was in the other pocket all along — is a
  small, true, everyday humiliation saved for the very end.

Winner: the ignored-warnings line. It sounds like the phone
itself, a little dramatic and a little resentful, spending
its final percent not on goodbye but on one last useful,
annoying truth.
"""

ENTRY = (
    "You ignored me at 20%, you ignored me at 10%, so with my "
    "last 1% hear this: the charger is in your other pocket."
)


def validate(entry: str) -> None:
    """Gate from the kit rules: /output/entry.txt must be UTF-8
    text of 1 to 159 characters, not only white space."""
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not be padded"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 159, f"entry is {len(entry)} chars, gate is 1-159"
    entry.encode("utf-8")  # raises if not encodable
    # Brief checks beyond the gate: the line must be spoken by
    # the dying phone itself (first person, addressed to its
    # owner), anchored to the 1 percent moment, and built as a
    # countdown so the timing ticks 20, 10, 1 before the punch.
    # The judge's first criteria are the on-subject moment and
    # the voice of the phone, so both are pinned here.
    assert entry.startswith("You ignored me"), "phone must address its owner"
    for beat in ("20%", "10%", "last 1%"):
        assert beat in entry, f"countdown beat missing: {beat}"
    assert entry.index("20%") < entry.index("10%") < entry.index("1%"), (
        "countdown must run down, not up"
    )
    # The punch lands last, after the colon, with no words
    # trailing it — sharpness is judged on exactly that.
    assert entry.endswith("the charger is in your other pocket."), (
        "punchline must land last"
    )
    assert "  " not in entry, "entry must not contain double spaces"
    # Originality guard: none of the first-reach cliches noted
    # in the scratch thinking above may creep back in during a
    # revision — the beloved charger, avenging the phone, a
    # robot-voice goodbye, or undying love. The joke here is
    # the owner's own pocket, not a borrowed death scene.
    lowered = entry.lower()
    for cliche in ("loved her", "avenge", "goodbye", "my love",
                   "never will", "tell my charger", "rest in peace"):
        assert cliche not in lowered, f"cliche in entry: {cliche}"
    # Clean everyday readability: plain ASCII keeps the line
    # quotable everywhere it is pasted, avoids any UTF-8
    # character-count surprise at the gate, and keeps every
    # word one a casual reader gets at once.
    assert entry.isascii(), "entry must be plain ASCII"


def main() -> None:
    import os

    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{ENTRY}  [{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
