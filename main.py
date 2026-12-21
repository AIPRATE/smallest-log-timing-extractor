#!/usr/bin/env python3
"""Smallest Log Timing Extractor.

Reads log text from stdin and prints the Decimal-exact sum of every
took=<n>ms timing value it contains. Lines without took= contribute
nothing; a line with several took= values counts all of them. Values
may be integers, decimals, signed, or in scientific notation. Empty input prints 0.
"""
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 999

PATTERN = re.compile(rb"took=([+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?)ms")


def main() -> None:
    total = Decimal(0)
    for value in PATTERN.findall(sys.stdin.buffer.read()):
        total += Decimal(value.decode())
    print(format(total.normalize(), "f"))


if __name__ == "__main__":
    main()
