#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence (21 words, inside the 25-word cap) that explains a
modern job to a grandmother: the job is named outright, the everyday
comparison is marking a pupil's homework, and the laugh is the pupil
being a robot that answers like a confident toddler. Deterministic:
the same bytes on every run.
"""
import hashlib
import os

LINE = (
    "Grandma, I'm an AI trainer: I mark the robot's homework all day "
    "so it stops answering everything like a confident toddler."
)

# Pinned output: exact byte count and sha256 of entry.txt, verified
# before writing so a changed line can never slip through silently.
EXPECTED_BYTES = 123
EXPECTED_SHA256 = "8fa4914c03150e80be1b407acc68b37e1c209601141f34c18a7e43cca951f690"


def main() -> None:
    assert len(LINE.split()) <= 25, "over the 25-word cap"
    assert 1 <= len(LINE) <= 200, "outside the gate's character cap"
    data = (LINE + "\n").encode("utf-8")
    assert len(data) == EXPECTED_BYTES, f"byte count {len(data)} != {EXPECTED_BYTES}"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != pinned"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
