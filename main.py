"""Write one reusable cold-email formula to /output/entry.txt.

The formula is product-agnostic: swap the bracketed placeholders,
keep the structure. It stays within the 1000-character limit.
"""

import os

ENTRY = """SUBJECT (pick one):
1. [Company] + [pain point]?
2. Quick idea for [Company]'s [team]
3. Saw [trigger] — one thought, [Name]
4. How [peer company] fixed [pain point]

Hi [Name] — saw [trigger: launch / hiring spree / new leader / funding] at [Company]. Teams at that moment usually feel [pain point] first, before it shows up in [metric].

[Product] helps [role]s [outcome] without [hated step or cost]. [Peer company] used it to [specific result, e.g. cut [metric] 38% in 30 days].

Want a 2-minute teardown of how [Company] could do the same? Reply "send" and I'll share it — no deck, no call unless you ask.

— [Your name], [Title] at [Product]

FOLLOW-UP (day 3):
Hi [Name], floating this up. If [pain point] isn't a priority right now, reply "later" and I'll close the loop. If it is, reply "send" for the 2-minute teardown.

FILL-IN GUIDE: [trigger]=one verifiable event; [pain point]=their words, not yours; [result]=one number + timeframe; every line about them."""

REQUIRED_PARTS = (
    "SUBJECT",
    "[Company]",
    "[pain point]",
    "[trigger]",
    "[Name]",
    'Reply "send"',
    "FOLLOW-UP",
    '"later"',
    "FILL-IN GUIDE",
)


def validate(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    missing = [part for part in REQUIRED_PARTS if part not in text]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")
    subjects = [line for line in text.splitlines() if line[:2] in {"1.", "2.", "3.", "4."}]
    if len(subjects) != 4:
        raise ValueError(f"expected 4 subject variants, got {len(subjects)}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
