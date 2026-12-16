# Performance tracker - 2026-12-16   (reconciled through 2026-12-16)

## ALERTS
- VINTAGE agri_event: 10 historical row(s) restated (net +400 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261216090859_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-16: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: agri_event current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 9930 CNY, first 2026-12-11); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- BACKTEST REVISED: agri_event -- 7 mature row(s) changed since last run (net +200 CNY, largest 2026-03-06 +29955 -> +27930; first 2026-02-26, last 2026-03-06). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-16: 5 unbenchmarked leg(s), +695 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-16, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -38,430 | expected (1.6 x bt -27,014) = -43,222 | gap +4,792
  exec_cost +5,275 (slip +4,580, unbench +695) | marking -4,340 | bookdiff +5,483 (carry +12,466, new -6,983) | intraday -8,867 | offbook +0 (0 contract(s)) | residual -7,513 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +25,304 is held out of resid
  fees +2,347 | broker residual -0 -> live net -40,777

## Cumulative bridge (live since 2026-08-18, 80 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,212,361 | -133,690 | -2,730 | +112,632 | -5,940 | +1,450 | +25,304 | +9,463 | +1,218,850 | -96,845 | +15,454 | +1,137,460 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 80 | +1,137,460 | 3.96 | -330,281 | 61% |
| live net last-20d | 20 | +380,455 | 5.35 | -212,549 | 70% | (small sample)
| live net 2026-YTD | 80 | +1,137,460 | 3.96 | -330,281 | 61% |
| bt scaled live-to-date | 80 | +1,212,361 | 3.79 | -381,526 | 66% |
| bt scaled last-20d | 20 | +484,642 | 5.92 | -144,056 | 65% | (small sample)
| bt scaled 2026-YTD | 80 | +1,212,361 | 3.79 | -381,526 | 66% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| live window (80d) | 37932 | 2203.6 | +110,845 | -3,040 | +113,885 | +0.54 | 401 | +22,845 |
exec-only bps over the window: +0.56; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 56 | 244 | 201.8 | -48,060 | +6,480 | -41,580 | -2.06 |
| IF | 39 | 134 | 165.7 | -33,000 | +3,930 | -29,070 | -1.75 |
| rb | 68 | 3057 | 93.0 | +24,070 | +4,630 | +28,700 | +3.08 |
| y | 69 | 530 | 45.9 | +20,495 | +3,145 | +23,640 | +5.15 |
| hc | 71 | 3195 | 103.0 | -30,170 | +6,910 | -23,260 | -2.26 |
| CY | 62 | 467 | 50.5 | +12,950 | +9,475 | +22,425 | +4.44 |
| zn | 60 | 689 | 86.6 | -23,675 | +1,838 | -21,838 | -2.52 |
| pg | 38 | 75 | 9.6 | +20,700 | +490 | +21,190 | +22.15 |
| al | 63 | 976 | 109.2 | +13,038 | +5,075 | +18,112 | +1.66 |
| FG | 79 | 1878 | 33.5 | +5,260 | +7,820 | +13,080 | +3.91 |
| pb | 67 | 1491 | 118.1 | +1,662 | +11,012 | +12,675 | +1.07 |
| ru | 58 | 222 | 43.0 | +10,500 | +925 | +11,425 | +2.66 |
| SA | 75 | 1565 | 31.1 | +5,700 | +5,440 | +11,140 | +3.58 |
| SF | 72 | 1341 | 39.5 | +10,150 | +790 | +10,940 | +2.77 |
| cs | 77 | 1921 | 47.5 | +4,710 | +5,375 | +10,085 | +2.12 |
| other (40) | - | 20147 | 1025.7 | +2,630 | +63,395 | +66,025 | +0.64 |
| all products | - | 37932 | 2203.6 | -3,040 | +136,730 | +133,690 | +0.61 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,576,620 | +407,138 | +427,213 | forward w=0.8 |
| Fundamental factor | yes | +1,029,336 | +753,626 | +725,367 | forward w=2 |
| Cross-product pairs | yes | +74,405 | +32,151 | -3,268 | forward w=1.5 |
| Calendar extended pool | yes | +632,530 | +47,646 | +71,713 | forward w=0.25 |
| Chemical fundamental | yes | +511,220 | +37,023 | -24,742 | forward w=1.5 |
| Agriculture event-driven | no | +33,715 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +387,701 | +51,286 | +119,248 | forward w=1 |
| Fund pipeline ensemble | yes | +1,971,666 | -24,593 | +17,051 | forward w=0.1 |
| Outright trend + basis | yes | +560,305 | +21,221 | +35,285 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -4,531 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | -2,182 | -54,448 | +5,976 | -35,016 | -2,628 | +0 | +25,304 | +2,079 | -4,268 | +0 | +0 | +26,753 | -38,430 |
| sum | +170,594 | +88,292 | -34,764 | -31,497 | +964 | +0 | +41,399 | -11,931 | -23,445 | +0 | +1,500 | +7,834 | +208,945 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | -1,609 | -15,189 | -2,678 | -110,464 |
| 2026-12-16 | +24,947 | -55,521 | -840 | -34,238 | +2,760 | +0 | - | +16,651 | -1,024 | -47,265 |
| sum | -12,033 | -74,283 | +300 | -36,239 | +2,048 | +0 | -1,856 | +23,673 | +11,666 | -86,725 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP | -10,560 | -12,390 | -14,640 | -13,000 | -3,800 | -2,520 | +540 | +9,360 | -6,040 | -8,260 | -61,310 | -34,060 |
| rb | +510 | -3,520 | +6,620 | -2,000 | +4,320 | -8,890 | -27,750 | -45,780 | -2,600 | +27,370 | -51,720 | +38,380 |
| IH | +420 | +1,020 | -2,160 | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -9,540 | -11,100 | -32,040 | +68,640 |
| ss | -4,900 | -2,050 | -8,450 | -6,775 | -1,825 | +3,725 | +225 | -5,725 | -5,100 | +4,650 | -26,225 | -975 |
| SR | +1,750 | -3,440 | -7,800 | -3,960 | +4,980 | +1,940 | -940 | +7,600 | -5,870 | -20,380 | -26,120 | +112,420 |
| pb | +6,400 | -3,850 | +5,050 | -8,300 | -975 | -19,825 | -13,200 | +26,625 | +17,225 | -27,325 | -18,175 | +25,025 |
| l | +12,540 | -16,280 | -21,140 | +7,105 | -30 | +11,735 | +10,810 | -39,225 | -7,580 | +23,930 | -18,135 | +137,540 |
| bu | +1,200 | -3,020 | -1,850 | -6,540 | +2,420 | +950 | -440 | -10,690 | -9,490 | +13,860 | -13,600 | -50,940 |
| pg | -1,780 | +640 | +3,480 | -1,440 | -2,120 | +780 | -480 | +4,460 | +0 | -17,080 | -13,540 | -36,740 |
| hc | -5,840 | +7,640 | -17,260 | -5,830 | -1,510 | +1,200 | +14,680 | +23,560 | +1,790 | -31,280 | -12,850 | -28,020 |
| eb | +8,095 | -10,460 | +1,185 | -3,130 | +7,580 | -325 | +1,875 | -20,610 | -35 | +4,005 | -11,820 | -5,140 |
| CY | -3,675 | +2,075 | -2,525 | -1,550 | +20,150 | -6,000 | -14,075 | +1,225 | -7,325 | +1,150 | -10,550 | -19,175 |
| br | +1,000 | +2,250 | -750 | -4,000 | -700 | +100 | -600 | -5,250 | +850 | +0 | -7,100 | -31,425 |
| ru | -3,000 | -450 | +2,000 | +350 | -1,200 | +600 | -800 | -700 | -1,350 | -800 | -5,350 | -5,800 |
| lc | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | -360 | -4,500 | -4,860 | -4,860 |
| other (30) | +11,625 | -26,655 | -33,130 | +23,480 | -865 | +59,500 | +33,220 | +28,040 | +23,800 | -36,440 | +82,575 | +376,130 |
| c | +5,370 | -880 | -2,070 | -1,490 | -3,630 | +5,660 | +1,170 | +6,470 | +7,970 | -680 | +17,890 | -14,790 |
| OI | +4,580 | -25,840 | +1,220 | -1,760 | +25,370 | -6,350 | +14,790 | +2,680 | +900 | +7,410 | +23,000 | +35,690 |
| jm | -1,830 | +4,320 | +23,250 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +25,740 | -40,230 |
| ni | +10,050 | +6,870 | +4,970 | +3,350 | +1,150 | -2,440 | +820 | +260 | +5,040 | -2,170 | +27,900 | +11,070 |
| IF | -960 | +3,300 | +5,640 | +2,820 | +2,460 | +1,380 | +18,120 | +1,080 | -6,420 | +2,460 | +29,880 | -64,680 |
| SF | +4,640 | +19,430 | +13,380 | +7,020 | -390 | +2,160 | -1,650 | +1,480 | +2,150 | -2,610 | +45,610 | +64,090 |
| p | +3,220 | +9,320 | -2,560 | -7,710 | -640 | +11,890 | +9,950 | +5,480 | +2,360 | +18,400 | +49,710 | +60,010 |
| sp | +16,400 | +11,460 | +340 | +22,380 | +8,500 | +11,800 | -29,980 | +11,660 | +5,140 | +560 | +58,260 | +66,840 |
| cu | +6,000 | +13,000 | +13,750 | +22,250 | -12,250 | -15,000 | +19,750 | +8,250 | +6,700 | +18,400 | +80,850 | +192,550 |
| al | -10,625 | -2,350 | +9,300 | +27,000 | -6,225 | +9,275 | +21,350 | +20,850 | +10,350 | +2,000 | +80,925 | +367,300 |
| all products | +50,630 | -29,860 | -24,150 | +47,670 | +44,310 | +67,585 | +46,285 | +22,340 | +22,565 | -38,430 | +208,945 | +1,218,850 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | +0 | -4,500 | +720 | -1,155 | -210 | -7,740 | -25,620 | -49,440 | -7,830 | +27,840 | -67,935 |
| fpe | AP | -10,080 | -11,963 | -15,062 | -12,350 | -3,395 | -2,604 | +564 | +9,776 | -7,068 | -8,685 | -60,867 |
| ks_branch | al | -11,740 | -9,620 | +4,560 | +1,460 | -1,760 | -10,100 | -10,260 | -8,220 | +1,680 | +3,040 | -40,960 |
| ks_ext | IH | +1,575 | -1,395 | -405 | -45 | +3,120 | +4,335 | -3,120 | -8,190 | -4,635 | -23,208 | -31,968 |
| fund_v3 | SR | +1,960 | +1,040 | -16,740 | -6,240 | -460 | +4,540 | -1,560 | +17,700 | -3,500 | -25,088 | -28,348 |
| fund_v3 | CY | -6,500 | +2,300 | -4,100 | -4,100 | +13,500 | -4,550 | -11,250 | +600 | -8,500 | +4,240 | -18,360 |
| fund_v3 | cs | +9,660 | -12,020 | -20,580 | -15,740 | -18,280 | +17,280 | +2,960 | +13,400 | +5,940 | +1,344 | -16,036 |
| china_pairs | l | +5,828 | -840 | -7,358 | -2,400 | -3,600 | -540 | +3,375 | -10,080 | +0 | +0 | -15,615 |
| stat_arb | ss | -3,000 | -750 | -4,200 | -3,000 | -2,400 | +1,500 | -350 | -2,550 | -2,100 | +2,160 | -14,690 |
| fund_v3 | pb | +5,750 | -3,950 | +7,300 | -5,950 | -1,600 | -18,450 | -14,250 | +25,200 | +18,900 | -27,440 | -14,490 |
| fund_v3 | ss | -2,600 | -950 | -4,200 | -3,000 | -1,600 | +1,500 | +350 | -1,950 | -2,300 | +1,520 | -13,230 |
| fund_v3 | SA | -960 | -6,720 | -1,800 | -3,680 | +480 | -2,560 | -1,760 | -3,840 | -2,480 | +10,176 | -13,144 |
| fund_v3 | y | -3,920 | -5,820 | -580 | -3,720 | +60 | +0 | -980 | +900 | -1,920 | +3,168 | -12,812 |
| fund_v3 | lh | +160 | -3,520 | -4,320 | -4,000 | -2,400 | -1,920 | +3,840 | +0 | +0 | +0 | -12,160 |
| ks_branch | hc | -2,536 | +1,008 | -3,456 | -5,312 | -24 | -1,680 | -3,984 | +2,056 | -2,968 | +4,902 | -11,994 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -14,400 | +19,025 | -157,855 | -149,670 | -1.23 | -7,150 | 32 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,282 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +9,525 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,605 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| stat_arb | 7 | 20261210091234_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -70 |
| fund_v3 | 16 | 20261215090733_9bfee9a54b60.csv | data | 9bfee9a | 2 | -10 |
| agri_event | 30 | 20261216090859_8f0b7b90cc1f.csv | data | 8f0b7b9 | 10 | +400 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-16): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 15 contract(s) (22%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 72 forward day(s), 8 legacy day(s)
merge weights (2026-12-16): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 80 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 70 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 30 day(s), max 9,930 CNY, 1 NEW, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-16 05:58 UTC
