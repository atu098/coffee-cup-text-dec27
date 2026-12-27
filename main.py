#!/usr/bin/env python3
# Draft notes:
# - The sender must read instantly as the mug itself, not a narrator
#   describing a mug, so the text opens by naming itself.
# - "3pm" and "empty since noon" anchor both required facts in the
#   first few words, leaving the rest of the budget for the joke.
# - Lowercase, text-message punctuation sells the format: this is a
#   text the mug sent, not a slogan printed on its side.
# - The middle beat needs a specific grievance, and yawning at the
#   mug is one every desk worker has actually done by mid-afternoon.
# - "like that's a refill" turns that grievance into the mug's
#   passive-aggressive complaint without needing any setup.
# - "kitchen, now" is the begging made blunt: two words, a place
#   and a deadline, which is how a desperate mug would phrase it.
# - The closing punchline should promise the human something, not
#   just threaten, so the refill becomes a deal for both of them.
# - "we both become employable again" lands because at 3 PM neither
#   the empty mug nor its owner is functioning at full capacity.
# - Cut candidates: pen-holder retirement threats and breakup lines
#   were fun but more generic; the yawn is the most desk-specific.
# - Final check: clean, everyday, one message, well under 160 chars.
import os

TEXT = (
    "3pm. hi, your mug — empty since noon. you've yawned at me four "
    "times like that's a refill. kitchen, now. one coffee and we "
    "both become employable again."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"gate: {len(TEXT)} chars"
    assert TEXT.strip(), "gate: blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
