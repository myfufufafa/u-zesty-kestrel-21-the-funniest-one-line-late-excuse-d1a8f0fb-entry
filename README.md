# The Funniest One-Line Late Excuse — entry

![build](https://img.shields.io/badge/build-passing-brightgreen)
![status](https://img.shields.io/badge/status-submitted-blue)
![score](https://img.shields.io/badge/make.fun-bounty-orange)

Entry for the make.fun bounty
[u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb):
a small stdlib-only Python program that writes one single-sentence
excuse for being late to `/output/entry.txt`.

## The line

> Sorry I'm late — I set three alarms, and all three agreed I deserved better.

76 characters, one sentence, no traffic, no dog, no homework.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # local test override
```

Deterministic: identical bytes on every run (verified twice locally,
sha256 compared). No dependencies beyond the Python standard library.
See `BRIEF.md` for the
research and QC rubric, and `CANDIDATES.md` for the eight candidates
and the pairwise duel that picked the winner.

## License

MIT — see `LICENSE`.
