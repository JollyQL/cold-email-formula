"""Write one reusable cold-email formula to /output/entry.txt."""

import os

ENTRY = """SUBJECT — pick one:
1. [Company]'s [pain point] — a 12-minute fix?
2. Quick idea for [team]'s [metric]
3. Saw [trigger] — worth a look, [Name]?
4. How [peer company] cut [pain point] by [result]

Hi [Name] — saw [specific trigger: launch / new hire / post] at [Company]; congrats. Most [roles] I speak with want [desired outcome] without [usual cost or hassle].

[Product] helps [similar teams] get [concrete result] by [one plain-English mechanism]. [Peer company] used it to [result] in [timeframe].

Worth a look? Reply "send" and I'll share a 2-minute teardown of how it would work for [Company] — no deck, and no call unless you ask.

— [Your name], [Product]

FOLLOW-UP (day 3) — Subject: Re: [subject above]
[Name], quick bump: if [pain point] isn't a priority, reply "later" and I'll close the loop. If it is, shall I send the 2-minute teardown for [Company]?
— [Your name]

Fill in: one real trigger, one peer result, one metric — swap the brackets, keep every other word."""

REQUIRED = ("SUBJECT", "FOLLOW-UP", "[Company]", "[Name]", "Reply")


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    missing = [part for part in REQUIRED if part not in ENTRY]
    if missing:
        raise ValueError(f"entry is missing: {missing}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
