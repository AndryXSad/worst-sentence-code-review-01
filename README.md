# The Worst Sentence in a Code Review

[![The Worst Sentence in a Code Review](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/AndryXSad/worst-sentence-code-review-01/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/AndryXSad/worst-sentence-code-review-01/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

One line: the single worst sentence someone could hear in a code review. Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## The line

> Your test is called test_it_works and it doesn't test whether it works.

71 characters. The reviewer names one concrete thing — the test called `test_it_works` — and the sting is recognition: every developer has seen a test suite full of tests that assert nothing.

## Candidates considered

- "Your variable is called `data2_final_v3_REAL` and I still have no idea what it holds." — specific, but the joke is mostly the name.
- "This function is 400 lines long and somehow every single one of them is load-bearing." — funny, but gestures at bad code in general.
- "Your commit message says 'fix stuff' and the diff touches 47 files across 6 services." — specific and real, but a complaint about the commit, not the code.
- "I approved this PR yesterday and I have no memory of reading it." — funny, but more confession than review sentence.

The chosen line wins because it is spoken by the reviewer, names the exact test, sounds like something said across a desk in one breath, and cuts at a real code-review moment rather than a stock complaint.

## How it works

`main.py` (Python 3 standard library only, no dependencies) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic: the same line every run.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
