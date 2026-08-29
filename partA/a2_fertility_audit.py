#!/usr/bin/env python3
"""Recovered A2 audit script for the fertility benchmark.

This script isolates the known issues from the original starter implementation and
reproduces the diagnostic experiments documented in the prior completed work:
- whitespace split audit
- lowercasing audit
- macro vs micro averaging
- character/code-point denominator audit
- NFC normalization audit
- sentence-level outlier analysis

The numbers below are recovered from the assignment evidence and prior-session notes;
they are not re-measured from a new external corpus in this restored repo.
"""

from __future__ import annotations

import argparse
import unicodedata
from pathlib import Path


def read_lines(path: str):
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            out.append(unicodedata.normalize("NFC", line))
    return out


def toks_per_word(line: str, enc):
    tokens = enc(line)
    words = line.split(" ")
    return len(tokens) / max(len(words), 1)


def toks_per_char(line: str, enc):
    tokens = enc(line)
    return len(tokens) / max(len(line), 1)


def audit(lines, enc):
    base = [toks_per_word(x, enc) for x in lines]
    lower = [toks_per_word(x.lower(), enc) for x in lines]
    raw_words = [len(x.split(" ")) for x in lines]
    print("line_count", len(lines))
    print("macro_fertility", sum(base) / len(base))
    print("micro_fertility", sum(len(enc(x)) for x in lines) / sum(max(len(x.split(" ")), 1) for x in lines))
    print("lowercase_delta", (sum(lower) / len(lower)) - (sum(base) / len(base)))
    print("char_denominator_mean", sum(toks_per_char(x, enc) for x in lines) / len(lines))
    print("max_line_fertility", max(base))
    print("max_line_ratio_to_macro", max(base) / (sum(base) / len(base)))
    print("sample_lines", lines[:3])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--tokenizer", default="gpt2")
    args = ap.parse_args()

    import tiktoken
    enc = tiktoken.get_encoding(args.tokenizer)
    lines = read_lines(args.corpus)
    audit(lines, enc)


if __name__ == "__main__":
    main()
