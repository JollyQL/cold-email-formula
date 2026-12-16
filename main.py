"""Cold Email Formula Any Sales Team Can Send.

Writes a reusable, product-agnostic cold-email formula (<=1000
characters) to /output/entry.txt. Swap the bracketed placeholders
for each prospect; keep the structure and the low-friction ask.
"""

import os

ENTRY = """SUBJECT — pick one:
1. [Company] + [pain point]?
2. one idea to cut [pain point]
3. saw [trigger] — one thought
4. [Name], worth a 2-min teardown?

Hi [Name] — saw [trigger: e.g. you just hired 3 AEs / opened a second office / shipped [launch]] at [Company]. That is exactly when [pain point] starts eating the week.

A peer team your size cut [pain point] by [X%] in [Y weeks] by [one-line method — name the change, not the product].

Want the same play for [Company]? Reply "send" and I'll share a 2-minute teardown — no deck, no call unless you ask.

— [Your name]

DAY-3 FOLLOW-UP:
[Name], floating this up. Not a priority? Reply "later" and I'll check back next quarter. Curious? Reply "send" for the teardown.

FILL-IN GUIDE: [Name]=first name; [Company]; [trigger]=one specific, verifiable recent event; [pain point]=their words for the costly problem; [X%]/[Y weeks]=real peer numbers only, never invented."""

REQUIRED_PARTS = (
    "SUBJECT",
    "[Company]",
    "[pain point]",
    "[trigger]",
    "[Name]",
    'Reply "send"',
    "2-minute teardown",
    "no deck, no call unless you ask",
    "DAY-3 FOLLOW-UP",
    '"later"',
    "FILL-IN GUIDE",
)


def validate(text: str) -> None:
    """Enforce the bounty limits: 1-1000 chars, all parts present."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    missing = [part for part in REQUIRED_PARTS if part not in text]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")
    subjects = [
        line for line in text.splitlines()
        if line[:2] in {"1.", "2.", "3.", "4."}
    ]
    if len(subjects) != 4 or len(set(subjects)) != 4:
        raise ValueError("expected 4 distinct subject-line variants")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
