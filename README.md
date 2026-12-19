# makefun-bug-lines-c70c1b1b-r2

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tongsang199712-cyber/makefun-bug-lines-c70c1b1b-r2/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tongsang199712-cyber/makefun-bug-lines-c70c1b1b-r2/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

R2 entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam". The program writes one line to `/output/entry.txt`: the subject line of a software bug report in which the reporter is obviously the one at fault — an email app blamed for permanently deleting the only copies of 312 emails the reporter was keeping safe in Trash.

The line was picked from five candidates judged against the published brief (on-subject, ordinary-reader laugh, unmistakable blunder, one-breath turn on the last words, concrete and fresh detail); the full candidate list and reasoning live in the docstring of `main.py`. This angle is deliberately unrelated to the R1 entry (a printer printing 47 boarding passes for 47 clicks): the blunder here is using the Trash folder as a storage vault, not repeated clicking.

## Run

```bash
python3 main.py
```

Writes the entry line to `/output/entry.txt` (or to the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `./output/entry.txt` if that location is not writable). Before writing, the program asserts the sealed gate (UTF-8, 1–200 characters, single line, non-blank); after writing, it reads the file back and asserts the bytes match the checked line. It prints the character count and the line.

## License

MIT
