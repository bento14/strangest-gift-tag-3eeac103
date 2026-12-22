"""Strangest Gift Tag entry.

Draft A (first write, 111 chars):
To: Neighbors, sorry our inflatable Santa is on your roof again,
he will pay rent in hot cocoa. From: Number 12

Second editing pass (copywriter 5-pass: structure, cuts, clarity,
voice, power) -> final tag below (101 chars). Criterion-sliced
head-to-head (eval-frameworks) recorded in CANDIDATES.md.
"""
import os

TAG = (
    "To: Neighbors — sorry, our inflatable Santa has chosen "
    "your roof. He pays rent in cocoa. From: No. 12"
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
