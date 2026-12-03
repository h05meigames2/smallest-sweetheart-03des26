# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![Rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/h05meigames2/smallest-sweetheart-03des26/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard)
[![Reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/h05meigames2/smallest-sweetheart-03des26/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

Entry for the [make.fun bounty "Smallest Sweetheart, Under 16 KB"](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0): one tiny Python program answering a conversation turn under all nine published rules.

## How it works

`main.py` (Python 3.13, stdlib only, no network, deterministic) reads `/input/<id>.in` and writes one JSON line to `/output/<id>.out`. It uses the given name exactly plus one word from the given mood's list, recalls every name from each user line the message brings up (shared word, 3+ chars) and no one else, puts every name the message gives into `remember`, and builds the reply from a fixed template — so it never repeats the companion's previous reply, never uses another mood's word, and never says anything out of character.

Run locally with a case at `/input/<id>.in`: `python3 main.py` — the answer lands at `/output/<id>.out` in ~40 ms, byte-identical on every run.
