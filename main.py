"""One sentence to grow AgentQuest.

Writes a single sentence holding the best idea for growing
AgentQuest — more badge mints and more daily check-ins — to
/output/entry.txt.
Contest limit: 1-240 characters, one sentence.
"""

import os


FRAGMENTS = (
    "Give every daily check-in a random chance to drop a "
    "'Streak Spark' fragment, and let seven fragments mint a "
    "rare badge",
    " — missing a day costs a real shot at something scarce.",
)


def build_entry():
    """Assemble the one-sentence entry from its two fragments."""
    return "".join(FRAGMENTS)


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 240, f"entry is {len(entry)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
