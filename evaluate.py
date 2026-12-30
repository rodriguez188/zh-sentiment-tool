"""Evaluate the lexicon analyzer on examples.jsonl.

This benchmark is the shared test set for the v0.2 comparison: the same
36 balanced examples (12 positive / 12 negative / 12 neutral) will be
run through a Hugging Face Chinese sentiment model so the two methods
can be compared on identical inputs.

Usage:
    python evaluate.py
"""

import json
from collections import Counter
from pathlib import Path

from sentiment import analyze


def main() -> None:
    path = Path(__file__).with_name("examples.jsonl")
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    mistakes = []
    for row in rows:
        predicted = analyze(row["text"])["label"]
        if predicted != row["label"]:
            mistakes.append((row["text"], row["label"], predicted))
    correct = len(rows) - len(mistakes)
    print(f"Examples: {len(rows)}  {dict(Counter(r['label'] for r in rows))}")
    print(f"Lexicon accuracy: {correct}/{len(rows)} = {correct / len(rows):.1%}")
    for text, expected, predicted in mistakes:
        print(f"  MISS expected={expected} predicted={predicted}  {text}")


if __name__ == "__main__":
    main()
