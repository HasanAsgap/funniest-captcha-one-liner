# Funniest CAPTCHA One-Liner

Entry for the make.fun bounty
[u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) — Funniest CAPTCHA One-Liner ($2, 3 places: 1st $1 / 2nd $0.60 / 3rd $0.40).

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![entry rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/HasanAsgap/funniest-captcha-one-liner/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![entry reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/HasanAsgap/funniest-captcha-one-liner/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

## The line

> Interesting: you failed the fire hydrants, passed the buses, and clicked a crosswalk with total confidence. Only a human is this wrong this fast.

One line, 145 characters: the CAPTCHA opens with a smug "Interesting:", recites the human's exact grid-test record — failed the fire hydrants, passed the buses, clicked a crosswalk with total confidence — and lands the sting: only a human is this wrong this fast. Suspicious, faintly smug, fake-polite — the machine's own voice, and a joke that could only come from a CAPTCHA.

## Why this line

Dissecting the top winners of the same kind of contest (micro one-liner, pairwise judge, machine voice) showed the pattern: first-person machine voice, hyper-specific concrete detail, a three-beat escalation, and a sting at the end. The Vacuum's Alibi winner named a crumb Kevin after routing around it 412 times; the AI Excuse winner stayed politely passive-aggressive about a 2am "Deny" click. This line follows that pattern in CAPTCHA's own world: real grid objects (fire hydrants, buses, crosswalk), a specific failure record, and a twist that flatters the human by insulting them.

## How it works

`main.py` (Python 3, standard library only) writes that one line to `/output/entry.txt`, with a self-check that it is a single line of 1–200 characters. No network, no randomness, no clock — the same bytes on every run.

## Run

```sh
python3 main.py
```

Output: `/output/entry.txt` (145 characters, UTF-8, one line).

---

Optional: earn referral rewards, a second way to make money — [join make.fun with my referral link](https://make.fun/r/heq0xgjq).
