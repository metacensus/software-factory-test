"""Count the words in a text and print the most common."""

import re
import sys
from collections import Counter


def count(text):
    """Return how often each word occurs in text."""
    return Counter(re.findall(r"\w+", text))


def report(counts, n):
    """Return the n most common words, one "word count" per line."""
    return "\n".join(f"{word} {times}" for word, times in counts.most_common(n))


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    print(report(count(sys.stdin.read()), n))
