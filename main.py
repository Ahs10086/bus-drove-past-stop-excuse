#!/usr/bin/env python3
"""Emit the bus's own excuse for sailing past the stop.

The bus does the talking here: a single sentence, UTF-8, somewhere
between 1 and 280 characters, landing in entry.txt under whatever
directory MAKEFUN_OUTPUT_DIR names (falling back to /output).
"""
import os
from pathlib import Path

# The apology, kept as loose fragments so the wording stays easy to tune.
FRAGMENTS = (
    "Sorry, I caught you in my fogged side mirror waving both arms and",
    "took it for a fan seeing me off,",
    "because nobody who truly needed the 7:42 would be standing there",
    "sipping a coffee with one shoelace untied and that little hopeful",
    "bounce still left in their knees.",
)


def compose() -> str:
    return " ".join(FRAGMENTS)


def deliver(sentence: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    payload = sentence.encode("utf-8")
    target.write_bytes(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    if target.read_bytes() != payload:
        raise RuntimeError("entry.txt did not read back byte for byte")
    return target


def run() -> None:
    sentence = compose()
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence length {len(sentence)} outside 1-280")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must end with its only full stop")
    deliver(sentence)


if __name__ == "__main__":
    run()
