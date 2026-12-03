# Smallest Sweetheart

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/daring-falcon-58/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/leaderboard)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/daring-falcon-58/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

One offline Python 3.13 program, `main.py`, that answers one conversation turn: it reads the case from `/input/<id>.in` and writes one JSON line, reply plus remember list, to `/output/<id>.out`.

The reply always holds the given name exactly as given, one word from the given mood's list, every name of every earlier user line the message brings up, and a fixed extra word so it never repeats the companion's previous reply; the remember list holds every name the message gives.

Measured with the kit's own checker: 10/10 public examples pass, plus 28 self-made cases covering every hidden-test feature the rules list.
