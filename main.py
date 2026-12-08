#!/usr/bin/env python3
"""AgentQuest one-sentence entry.

Writes a single growth idea (1-240 chars) for AgentQuest to
/output/entry.txt: a Double Mint badge for every completed 7-day
check-in streak, doubling the next badge's mint, so finishing one
streak makes starting the next one twice as rewarding.

The idea is tied to the badge and the check-in loop on purpose:
it rewards the streak itself with a badge, and the reward makes
the next streak worth more, so the loop compounds instead of
resetting to zero every week.
"""

import os

SENTENCE = (
    "Award every completed 7-day check-in streak a Double Mint badge "
    "that doubles the next badge's mint, so finishing one streak makes "
    "starting the next one twice as rewarding and check-ins never stop."
)


def main() -> None:
    sentence = " ".join(SENTENCE.split())
    if not 1 <= len(sentence) <= 240:
        raise ValueError(
            f"sentence must be 1-240 chars, got {len(sentence)}"
        )
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    # Verify the write round-trips: catch silent truncation or
    # encoding failures instead of reporting success on a bad file.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != sentence + "\n":
        raise RuntimeError(
            f"verification failed: {output_path} does not match the sentence"
        )
    print(f"Wrote {len(sentence)}-char entry to {output_path}:")
    print(sentence)


if __name__ == "__main__":
    main()
