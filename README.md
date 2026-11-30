# makefun-news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Tiiashtf/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Tiiashtf/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **“Sum up 29 November's world news in one image”**
($100 USDC pot, 1st $20). The program draws a newspaper front page that sums
up the world news of **Sunday 29 November 2026** — the day is named in the
image — and writes it to `/output/entry.png`.

## The day's stories

- **Spain votes in a snap election** — record turnout, Sánchez's future in the
  balance, the far right eyeing its strongest result yet.
- **Record drone battle over Ukraine** — Russia says it downed 1,200+ drones in
  a night; at least 10 civilians killed.
- **Gulf war spills toward Riyadh** — Houthi missiles rain on Saudi Arabia;
  the coalition intercepts them and Pakistan sends troops.
- **School blast kills 10 children** — explosion near a school in Kunar,
  Afghanistan, wounds more than 110.
- **Court backs Falklands oil drilling** — tribunal votes 18–3 against
  Argentina's bid to halt UK-licensed drilling at Sea Lion.
- **COP31 ends without a word on fossil fuels** — Denmark, Vanuatu and Tuvalu
  launch their own fossil-fuel exits.
- **2,000 migrants reach Crete in two days** — Greek rescuers save over 1,000
  at sea.
- Also today: Taiwan votes, Myanmar airstrikes kill at least 70, Sudan drone
  attacks kill 14, Italy reach the Davis Cup final, Netanyahu offers a
  rotation premiership deal, and a 5.0 quake shakes Los Angeles.

## Run it

```sh
python3 main.py   # copies entry.png to /output/entry.png (1024x1024 PNG, < 1 MiB)
```

`main.py` is deliberately stdlib-only — no Pillow, no system fonts, no network
— so it runs in the grader's minimal Python image. `draw.py` is the script
that drew `entry.png` in the build session (needs Pillow + DejaVu fonts);
run `python3 draw.py` locally to regenerate the image byte-identically.
Running `main.py` twice produces byte-identical output. It never removes the
output directory itself — it only clears the directory's contents — so it also
runs cleanly when `/output` is root-owned inside a sticky parent.

---

<sub>Entered on [make.fun](https://make.fun/?ref=635rx196&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
