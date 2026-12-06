# Funniest Screenshot On Your Phone

[![make.fun](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/cholick0/funniest-screenshot-dec6/rank.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
[![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/cholick0/funniest-screenshot-dec6/reward.svg)](https://make.fun/bounty/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)

A make.fun bounty entry: one phone screenshot, exactly as captured at 06.07 — an Alarm app whose seven escalating alarms ("Bangun", "Bangun. Beneran.", "Tunda = gagal", "Alarm terakhir (bohong)", "KAMU TELAT", "Bos telepon 2x. Angkat.", "Ya sudah. Ngopi dulu.") all failed, a message from Mama dropping in ("Udah bangun belum? Ini Mama, bukan alarm."), and a 1% battery.

`main.ts` (Node 22, standard library only) validates `assets/entry.png` against the gate caps and copies it to `entry.png` in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`). `tools/make_entry.py` draws the screenshot.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
