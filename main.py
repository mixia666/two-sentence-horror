#!/usr/bin/env python3
"""Two-Sentence Horror: write the story to /output/entry.txt (or argv[1]).

The story is exactly two sentences and 183 characters: a calm nightly
ritual in the first sentence, and in the second the quiet discovery that
someone — or something — has already performed it.
"""
import os
import sys

STORY = (
    "Every night I lock the front door twice and leave the porch light "
    "on for my wife. Tonight the light was already burning and both "
    "locks were already done, and my wife died last spring."
)


def check(story: str) -> None:
    """Self-check: one line, 1-200 chars, exactly two sentences."""
    assert "\n" not in story, "story must be a single line"
    assert 1 <= len(story) <= 200, f"story is {len(story)} chars, need 1-200"
    sentences = [s for s in story.split(". ") if s.strip()]
    # Splitting on '. ' yields the first sentence plus the remainder of
    # the second; the final sentence keeps its closing period.
    assert len(sentences) == 2, f"need exactly 2 sentences, got {len(sentences)}"
    assert story.endswith("."), "story must end with a period"


def main() -> None:
    check(STORY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
