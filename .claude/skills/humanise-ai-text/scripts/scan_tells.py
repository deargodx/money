#!/usr/bin/env python3
"""Count common AI-writing tells in a draft and report sentence-length variety.

This is an editing aid. It reports patterns a human editor would review.
It does not estimate whether any AI detector would flag the text, and its
output should not be used as a detection score.

Usage:
    python3 scan_tells.py draft.txt
    cat draft.txt | python3 scan_tells.py -
    python3 scan_tells.py draft.txt --json
"""

import argparse
import json
import re
import statistics
import sys
from collections import Counter

# Stock phrases that announce a point instead of making it.
STOCK_PHRASES = [
    "it's important to note",
    "it is important to note",
    "it's worth noting",
    "it is worth noting",
    "in today's fast-paced",
    "in today's digital",
    "in today's world",
    "in the ever-evolving",
    "in an era of",
    "plays a crucial role",
    "plays a pivotal role",
    "play a crucial role",
    "a testament to",
    "stands as a testament",
    "serves as a testament",
    "navigate the complexities",
    "navigating the complexities",
    "the landscape of",
    "in conclusion",
    "in summary",
    "to sum up",
    "all in all",
    "at the end of the day",
    "it goes without saying",
    "rest assured",
    "look no further",
    "let's dive in",
    "let's delve",
    "dive into",
    "game-changer",
    "game changer",
    "unlock the potential",
    "take your .* to the next level",
    "i hope this email finds you well",
    "i hope this finds you well",
    "feel free to reach out",
    "don't hesitate to",
    "a wide array of",
    "a wide range of",
    "a variety of",
]

# Vocabulary that clusters heavily in model output. Strong signals in groups.
STRONG_WORDS = [
    "delve", "delves", "delving", "tapestry", "underscore", "underscores",
    "realm", "multifaceted", "intricate", "vibrant", "bustling", "showcase",
    "showcases", "embark", "pivotal", "testament",
]

# Common in model output but also common in human writing. Check context.
WEAK_WORDS = [
    "crucial", "robust", "seamless", "seamlessly", "leverage", "leveraging",
    "foster", "fostering", "harness", "empower", "holistic", "paramount",
    "meticulous", "synergy", "enhance", "notably", "ultimately", "moreover",
    "furthermore", "additionally", "navigate", "landscape", "journey",
    "groundbreaking", "transformative",
]

NEGATIVE_PARALLEL_PATTERNS = [
    r"\bnot (just|only|merely)\b[^.?!]{0,80}\bbut\b",
    r"\bisn't just\b[^.?!]{0,60}\b(it's|it is)\b",
    r"\bit's not (just )?about\b[^.?!]{0,60}\bit's\b",
]

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])[\"')\]]*\s+(?=[\"'(\[]?[A-Z0-9])")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")


def split_sentences(text: str) -> list[str]:
    """Split prose into sentences. Good enough for an editing aid, not a parser."""
    flat = re.sub(r"\s+", " ", text.strip())
    parts = SENTENCE_SPLIT.split(flat)
    return [p.strip() for p in parts if WORD.search(p)]


def count_phrase(text_lower: str, phrase: str) -> int:
    if any(ch in phrase for ch in ".*?+[]()"):
        return len(re.findall(phrase, text_lower))
    return len(re.findall(r"\b" + re.escape(phrase) + r"\b", text_lower))


def scan(text: str) -> dict:
    lower = text.lower()
    words = WORD.findall(text)
    word_count = len(words)
    sentences = split_sentences(text)
    sentence_lengths = [len(WORD.findall(s)) for s in sentences]

    stock_hits = {}
    for phrase in STOCK_PHRASES:
        n = count_phrase(lower, phrase)
        if n:
            stock_hits[phrase] = n

    strong_hits = {w: n for w in STRONG_WORDS if (n := count_phrase(lower, w))}
    weak_hits = {w: n for w in WEAK_WORDS if (n := count_phrase(lower, w))}

    negative_parallels = sum(len(re.findall(p, lower)) for p in NEGATIVE_PARALLEL_PATTERNS)

    em_dashes = text.count("—") + len(re.findall(r"(?<=\S) -- (?=\S)", text))
    em_dash_per_100 = round(em_dashes / word_count * 100, 2) if word_count else 0.0

    openers = Counter(
        (WORD.findall(s) or [""])[0].lower() for s in sentences if WORD.findall(s)
    )
    repeated_openers = {
        w: n for w, n in openers.most_common(5)
        if n >= 3 and sentences and n / len(sentences) >= 0.15
    }

    rhythm = {}
    if len(sentence_lengths) >= 3:
        mean = statistics.mean(sentence_lengths)
        stdev = statistics.pstdev(sentence_lengths)
        cv = stdev / mean if mean else 0.0
        rhythm = {
            "mean_words": round(mean, 1),
            "stdev_words": round(stdev, 1),
            "coefficient_of_variation": round(cv, 2),
            "low_variety": bool(len(sentence_lengths) >= 8 and cv < 0.35),
        }

    return {
        "word_count": word_count,
        "sentence_count": len(sentences),
        "stock_phrases": stock_hits,
        "strong_vocabulary": strong_hits,
        "weak_vocabulary": weak_hits,
        "negative_parallelisms": negative_parallels,
        "em_dashes": em_dashes,
        "em_dashes_per_100_words": em_dash_per_100,
        "repeated_sentence_openers": repeated_openers,
        "sentence_rhythm": rhythm,
    }


def render(report: dict) -> str:
    lines = [
        f"Words: {report['word_count']}   Sentences: {report['sentence_count']}",
        "",
    ]

    def section(title, items):
        if items:
            lines.append(f"{title} ({sum(items.values())}):")
            for k, v in sorted(items.items(), key=lambda kv: -kv[1]):
                lines.append(f'  - "{k}" x{v}')
            lines.append("")

    section("Stock phrases", report["stock_phrases"])
    section("Strong AI-vocabulary (clusters are the signal)", report["strong_vocabulary"])
    section("Weaker AI-vocabulary (check context)", report["weak_vocabulary"])

    if report["negative_parallelisms"]:
        lines.append(f"Negative parallelisms ('not just X, but Y'): {report['negative_parallelisms']}")
        lines.append("")

    lines.append(
        f"Em dashes: {report['em_dashes']} "
        f"({report['em_dashes_per_100_words']} per 100 words). "
        "Fine in moderation; flag if they repeat in every paragraph."
    )
    lines.append("")

    if report["repeated_sentence_openers"]:
        parts = ", ".join(f'"{w}" x{n}' for w, n in report["repeated_sentence_openers"].items())
        lines.append(f"Repeated sentence openers: {parts}")
        lines.append("")

    rhythm = report["sentence_rhythm"]
    if rhythm:
        msg = (
            f"Sentence length: mean {rhythm['mean_words']} words, "
            f"stdev {rhythm['stdev_words']}, CV {rhythm['coefficient_of_variation']}"
        )
        if rhythm["low_variety"]:
            msg += " -- low variety. Vary sentence length where the content allows."
        lines.append(msg)

    if not any([report["stock_phrases"], report["strong_vocabulary"],
                report["negative_parallelisms"], report["repeated_sentence_openers"]]):
        lines.append("")
        lines.append("No stock phrases or strong vocabulary found. Read it for tone and rhythm.")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", help="Text file to scan, or '-' for stdin")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of a text report")
    args = parser.parse_args()

    if args.path == "-":
        text = sys.stdin.read()
    else:
        with open(args.path, encoding="utf-8") as f:
            text = f.read()

    if not text.strip():
        print("No text to scan.", file=sys.stderr)
        return 1

    report = scan(text)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(render(report), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
