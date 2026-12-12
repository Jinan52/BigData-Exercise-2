#!/usr/bin/env python3
"""Hadoop Streaming reducer: output the three most frequent words."""

import sys
from itertools import groupby
from operator import itemgetter


def read_mapper_output(stream):
    for line in stream:
        parts = line.rstrip("\n").split("\t", 1)
        if len(parts) == 2:
            yield parts


def main():
    word_counts = []
    for word, group in groupby(read_mapper_output(sys.stdin), itemgetter(0)):
        try:
            total = sum(int(count) for _, count in group)
            word_counts.append((word, total))
        except ValueError:
            continue

    top_three = sorted(word_counts, key=lambda item: (-item[1], item[0]))[:3]
    for word, count in top_three:
        print(f"{word}\t{count}")


if __name__ == "__main__":
    main()
