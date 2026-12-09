#!/usr/bin/env python3
"""Pre-processing for OCR text of boxed (block-letter) forms, applied before the model sees a document.

Standard Indian claim forms (IRDAI Part A/B/C) print one box per character. OCR then returns
"K U L K A R N I   S H R I D H A R" and "1 8 4 5 0 0", which the model copies as-is or misreads
(1,84,500 read as 18,45,000; age "6 1" read as 6). This joins those runs back together:

  "K U L K A R N I   S H R I D H A R"   -> "KULKARNI SHRIDHAR"
  "B R H / F A M / 2 0 2 6 / 3 3 0 5 7 1" -> "BRH/FAM/2026/330571"
  "1 4 | 1 0 | 2 6"                      -> "14|10|26"
  "Rs. 1 8 4 5 0 0" / "years 6 1"        -> "Rs. 184500" / "years 61"

A run = single characters separated by single spaces with 3+ letters/digits making up at least 60% of
it, or exactly 2 single digits ("6 1"). Words of a
boxed run are separated by 2+ spaces and become one space. Ordinary text is left alone: no token
in a normal sentence is a lone character three times in a row.

  python3 scripts/normalize_ocr.py < doc.txt      (or import normalize)
"""
import re
import sys

# 2+ single characters separated by exactly one space, bounded by whitespace/line ends.
# Tick-box brackets and colons never belong to a boxed value ("[ ] Yes", "Name : K U L").
C = r"[^\s\[\]:]"
RUN = re.compile(rf"(?<!\S){C}(?: {C})+(?!\S)")


def _join(m):
    chars = m.group(0).split(" ")
    alnum = sum(c.isalnum() for c in chars)
    # A boxed value is mostly letters/digits ("B R H / 2 0 2 6", "1 4 | 1 0 | 2 6"); table cells
    # ("| 1 |"), arithmetic ("x 3 =") and ranges ("1 - 6") are not.
    if (alnum >= 3 and alnum / len(chars) >= 0.6) or (len(chars) == 2 and alnum == 2 and all(c.isdigit() for c in chars)):
        return "".join(chars)
    return m.group(0)


def normalize_line(line):
    out = RUN.sub(_join, line)
    if out == line:
        return line
    # Only on lines that had boxed runs: collapse the wide gaps between the joined words, but keep
    # the 3+ space column gaps that separate different fields ("... V A S A N T        b) Sl. No").
    return re.sub(r"(?<=[A-Z0-9&'.,/-]) {2,3}(?=[A-Z0-9&'(])", " ", out)


def normalize(text):
    return "\n".join(normalize_line(l) for l in text.split("\n"))


if __name__ == "__main__":
    sys.stdout.write(normalize(sys.stdin.read()))
