# Court Adjourned: One Reply That Ends the Group Chat

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Muspinku/makefun-group-chat-reply/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Muspinku/makefun-group-chat-reply/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26):
a tiny Python program that writes one chat-ending message (22 words,
inside the 280-character gate) to `/output/entry.txt`.

The reply ends the argument mechanically: whoever types next is
punished three ways from three different worlds — hosting Christmas
for 17, paying the $214.63 dinner split, and explaining Bitcoin to
Dad — so silence suddenly wins. Mock-official ruling, deadpan sting.

## Layout

- `main.py` — the whole entry, standard library only, no network. It
  re-checks the character and word gates before writing to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 -P -s main.py
```
