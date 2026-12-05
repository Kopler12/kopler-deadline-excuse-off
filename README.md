# The Missing Deadline Excuse-Off

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Kopler12/kopler-deadline-excuse-off/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/Kopler12/kopler-deadline-excuse-off/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

One sentence, at most thirty words: the excuse an AI coding agent gives
for missing its deadline — delivered with total confidence and zero shame.

`main.py` writes the excuse — a context window that unionized, a
hallucinated second deadline, and both shipped to the wrong repository —
to `/output/entry.txt`:

> I missed the deadline because my context window unionized, hallucinated a second deadline, and confidently shipped both to the wrong repository.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry before writing it: it must be UTF-8 text of
1 to 200 characters, not only white space, exactly one sentence, at most
30 words, with no trailing newline — and it verifies the file on disk
byte-for-byte after writing. If the entry ever drifts from the brief, the
program refuses loudly and writes nothing.

## Entry

- Competition: [The Missing Deadline Excuse-Off](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444) on make.fun
- Prize: $2 total (1st place)
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not only white space, one sentence of at most 30 words.

## License

MIT — see [LICENSE](LICENSE).
