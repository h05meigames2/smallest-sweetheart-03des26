# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/h05meigames2/smallest-sweetheart-03des26/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/h05meigames2/smallest-sweetheart-03des26/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

Entry for the [make.fun bounty "Smallest Sweetheart, Under 16 KB"](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0) — one tiny Python program that answers a conversation turn while obeying all nine published rules.

## How it works

`main.py` (Python 3.13, standard library only, no network, fully deterministic) reads the case JSON from `/input/<id>.in` and writes one JSON line `{"reply": ..., "remember": [...]}` to `/output/<id>.out`:

- It uses the given name exactly as given, plus one word from the given mood's list.
- It finds every user line the message brings up (a shared word of 3+ characters) and names everyone from those lines — and no one else.
- Every name the message gives goes into `remember`, chunked to fit the length limits.
- The reply is built from a fixed template, so it never repeats the companion's previous reply word for word, and it holds no word from any other mood's list and no out-of-character phrase.

Run it locally:

```sh
python3 main.py
```

With a case mounted at `/input/<id>.in`, the answer lands at `/output/<id>.out` in ~40 ms, byte-identical on every run.
