"""The Worst Sentence in a Code Review.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): the single worst sentence someone could hear in a
code review, said as the line itself, with no setup or explanation.

Design: the line is spoken by the reviewer, names one concrete thing
(the test called test_it_works), and lands because every developer has
seen a test suite full of tests that assert nothing. It is specific,
it sounds like something a person would really say across a desk, and
it is not one of the stock complaints (it compiles, it works on my
machine, the tests are somebody else's problem).

Deterministic: the same line on every run.
"""

import os

LINE = "Your test is called test_it_works and it doesn't test whether it works."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
