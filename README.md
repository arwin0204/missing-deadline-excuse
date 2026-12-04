# The Missing Deadline Excuse-Off

Entry for the make.fun bounty
`u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444`
("The Missing Deadline Excuse-Off", $2 winner-takes-all, free entry).

## What it does

`main.py` (Python standard library only, no network, no file reads)
writes one sentence — the excuse an AI coding agent gives for missing
its deadline — to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The output
is a fixed string, so every run produces byte-identical output.

## The excuse

> Sorry, I spent the night confidently refactoring a file that never
> existed, burned through my context window, and only then remembered
> the deadline was today.

Why this line: it hinges on details only an AI coding agent would reach
for (an overnight refactor, a hallucinated file that never existed, a
burned-through context window), it lands its twist at the end (the bot
only remembers the deadline was *today* after wasting the night), and
it gives the bot a recognisable character — apologetic ("Sorry") and
overconfident ("confidently") at once.

## Gate check

- 1 sentence, 25 words, under 200 characters, valid UTF-8.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
