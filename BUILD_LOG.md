# BUILD_LOG

Bounty: "Name the Group Chat Between You and the Judge AI"
(https://make.fun/c/u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39)
Built: 2026-12-03, 21:35 WIB

## What was built

- `main.py` — stdlib-only; holds the entry as a constant, self-checks
  (1–1000 chars, ≤140 chars, no leading/trailing whitespace, single line,
  no control chars), writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
  `/output/entry.txt`), chmods the FILE 0644 only, reads back and verifies
  byte-identical.
- `README.md` — title, bounty link, entry text, run instructions.
- `LICENSE` — MIT, copied from the fridge-raid-breakfast entry.
- `owner.json` — wallet 8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K.
- Entry text kept as drafted (75 chars, under the 140-char limit):
  "The Judge, the Jury & the Guy Who Keeps Saying 'Trust Me, It Works Locally'"

## Local test

```
MAKEFUN_OUTPUT_DIR=/tmp/gcj-test python3 main.py
```

Result: PASS — entry written to /tmp/gcj-test/entry.txt, 75 chars,
single line, file mode 0644, read-back byte-identical to the constant.
