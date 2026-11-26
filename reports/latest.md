# Performance tracker - 2026-11-26   (reconciled through 2026-11-26)

## ALERTS
- VINTAGE fund_v3: 1 historical row(s) restated (net -1 CNY, cause data, commit 0712a04) -- kept as vintages/fund_v3/20261126091151_0712a0472bd7.csv; the bridge keeps the as-shipped pins
- VINTAGE stat_arb: 1 historical row(s) restated (net +910 CNY, cause data, commit 9f7e9a7) -- kept as vintages/stat_arb/20261126091151_9f7e9a742805.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-11-26: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: ks_branch current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 82125 CNY, first 2026-11-23); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SLIPPAGE 2026-11-26: 2 unbenchmarked leg(s), -15 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-11-26, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -60,550 | expected (1 x bt -90,252) = -90,252 | gap +29,702
  exec_cost +9,120 (slip +9,135, unbench -15) | marking +63,575 | bookdiff +370 (carry +0, new +370) | intraday +90 | offbook +0 (0 contract(s)) | residual -26,063 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +850 is held out of resid
  fees +1,142 | broker residual +0 -> live net -61,692

## Cumulative bridge (live since 2026-08-18, 66 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +886,701 | -79,848 | +29,400 | +90,107 | -4,008 | -50 | +850 | -47,383 | +875,770 | -69,043 | +11,222 | +817,949 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 66 | +817,949 | 3.37 | -330,281 | 58% |
| live net last-20d | 20 | +473,974 | 6.97 | -146,509 | 60% | (small sample)
| live net 2026-YTD | 66 | +817,949 | 3.37 | -330,281 | 58% |
| bt scaled live-to-date | 66 | +886,701 | 3.28 | -381,526 | 65% |
| bt scaled last-20d | 20 | +570,364 | 6.88 | -127,026 | 65% | (small sample)
| bt scaled 2026-YTD | 66 | +886,701 | 3.28 | -381,526 | 65% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | 504 | 35.5 | +2,085 | -325 | +2,410 | +0.62 | 5 | +228 |
| 2026-11-16 | 540 | 42.9 | +14,910 | +13,128 | +1,782 | +3.92 | 8 | +28 |
| 2026-11-17 | 436 | 22.5 | -3,665 | -7,090 | +3,425 | -1.67 | 4 | -48 |
| 2026-11-18 | 689 | 27.1 | -5,590 | -6,510 | +920 | -2.45 | 3 | +1,895 |
| 2026-11-19 | 504 | 26.6 | -12,410 | -12,082 | -328 | -4.71 | 2 | +55 |
| 2026-11-20 | 485 | 23.4 | +18,405 | +17,610 | +795 | +7.95 | 2 | -25 |
| 2026-11-23 | 297 | 17.1 | -4,770 | -4,665 | -105 | -2.83 | 3 | +48 |
| 2026-11-24 | 287 | 23.9 | -9,365 | -9,605 | +240 | -4.23 | 5 | -85 |
| 2026-11-25 | 622 | 26.9 | -9,420 | -8,445 | -975 | -4.21 | 4 | +245 |
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| live window (66d) | 26355 | 1597.2 | +61,885 | -15,512 | +77,398 | +0.42 | 296 | +17,962 |
exec-only bps over the window: +0.52; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 44 | 175 | 144.9 | -31,200 | +5,460 | -25,740 | -1.78 |
| IF | 26 | 87 | 110.5 | -28,680 | +3,240 | -25,440 | -2.30 |
| hc | 58 | 2343 | 76.1 | -27,670 | +5,840 | -21,830 | -2.87 |
| CY | 49 | 373 | 40.7 | +14,100 | +7,025 | +21,125 | +5.19 |
| pg | 34 | 65 | 8.5 | +20,750 | +290 | +21,040 | +24.74 |
| al | 53 | 766 | 88.5 | +16,475 | +3,400 | +19,875 | +2.25 |
| rb | 55 | 2131 | 65.2 | +14,370 | +1,995 | +16,365 | +2.51 |
| zn | 48 | 517 | 66.7 | -16,525 | +1,362 | -15,162 | -2.27 |
| y | 56 | 397 | 34.9 | +10,310 | +2,430 | +12,740 | +3.65 |
| bu | 58 | 641 | 30.0 | -13,760 | +1,515 | -12,245 | -4.08 |
| SA | 62 | 1060 | 21.2 | +7,890 | +4,190 | +12,080 | +5.71 |
| pb | 54 | 1178 | 94.1 | +4,725 | +5,375 | +10,100 | +1.07 |
| pp | 61 | 429 | 18.9 | +8,658 | +652 | +9,310 | +4.94 |
| SF | 59 | 644 | 19.2 | +7,615 | +1,210 | +8,825 | +4.60 |
| cs | 64 | 1245 | 31.1 | +1,890 | +5,205 | +7,095 | +2.28 |
| other (39) | - | 14304 | 746.8 | -4,460 | +46,170 | +41,710 | +0.56 |
| all products | - | 26355 | 1597.2 | -15,512 | +95,360 | +79,848 | +0.50 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,264,550 | +186,588 | +221,719 | forward w=0.8 |
| Fundamental factor | yes | +994,269 | +721,807 | +639,885 | forward w=2 |
| Cross-product pairs | yes | +85,300 | +41,851 | +11,193 | forward w=1.5 |
| Calendar extended pool | yes | +602,710 | +41,443 | +108,312 | forward w=0.25 |
| Chemical fundamental | yes | +505,390 | +37,166 | -29,772 | forward w=1.5 |
| Agriculture event-driven | no | -1,055 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +308,956 | +2,829 | +29,198 | forward w=1 |
| Fund pipeline ensemble | yes | +1,824,971 | -35,327 | -509 | forward w=0.1 |
| Outright trend + basis | yes | +518,605 | +1,588 | +9,445 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +3,240 | named by no book that day or the day before |
| trading bucket | - | - | - | +32,281 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | +25,720 | +17,270 | +1,598 | -6,845 | -652 | +0 | +5,150 | +20,356 | +14,980 | +0 | +0 | +12,519 | +90,095 |
| 2026-11-16 | +42,372 | +44,060 | -4,905 | +3,780 | +9,698 | +0 | -9,495 | +21,178 | +3,188 | +0 | +0 | -7,000 | +102,875 |
| 2026-11-17 | +40,840 | +8,880 | -6,218 | -1,909 | -3,375 | +0 | -13,180 | +12,305 | -15,038 | +0 | +0 | +3,059 | +25,365 |
| 2026-11-18 | -42,252 | +43,890 | +8,482 | +6,179 | -2,985 | +0 | +4,010 | +14,961 | -5,422 | +0 | +0 | +14,027 | +40,890 |
| 2026-11-19 | +1,716 | +131,140 | +22,200 | +7,641 | -17,880 | +0 | -5,440 | -58,952 | -6,205 | +0 | +0 | +14,230 | +88,450 |
| 2026-11-20 | +10,400 | -24,460 | +11,348 | +35,759 | +1,958 | +0 | +4,215 | -37,628 | +3,755 | +0 | +0 | -4,381 | +965 |
| 2026-11-23 | +6,956 | +40,930 | -5,108 | -9,127 | -382 | +0 | +1,350 | +27,163 | +175 | +0 | +465 | -2,227 | +60,195 |
| 2026-11-24 | +39,456 | +47,220 | +4,252 | +17,995 | +810 | +0 | -11,925 | +2,664 | -10,398 | +0 | +0 | -27,820 | +62,255 |
| 2026-11-25 | -20,452 | -1,140 | -15,930 | -6,976 | -5,145 | +0 | -1,030 | -26,584 | +868 | +0 | +190 | -7,290 | -83,490 |
| 2026-11-26 | +18,324 | -102,580 | -7,275 | -2,111 | +20,902 | +0 | +850 | -6,728 | +15,177 | +0 | +0 | +2,890 | -60,550 |
| sum | +123,080 | +205,210 | +8,445 | +44,385 | +2,948 | +0 | -25,495 | -31,266 | +1,080 | +0 | +655 | -1,991 | +327,050 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | -40,452 | +8,720 | +2,962 | -7,659 | -14,955 | +0 | +4,729 | -14,154 | -4,085 | -64,893 |
| 2026-11-16 | +32,344 | -15,894 | -248 | +2,479 | +13,995 | +0 | -12,710 | +440 | +1,990 | +22,396 |
| 2026-11-17 | -26,696 | -22,456 | -5,460 | -224 | +4,868 | +0 | +8,546 | -7,176 | -252 | -48,850 |
| 2026-11-18 | -1,864 | +30,364 | +8,272 | +3,881 | -11,250 | +0 | +875 | +887 | +5,092 | +36,258 |
| 2026-11-19 | +11,768 | -56,964 | -1,770 | -1,804 | +13,560 | +0 | +10,834 | -837 | -7,542 | -32,755 |
| 2026-11-20 | +8,180 | +5,493 | -5,160 | +22,800 | -4,792 | +0 | -7,820 | +25,556 | +4,528 | +48,784 |
| 2026-11-23 | -32,832 | +30,029 | +3,195 | -51,547 | -6,188 | +0 | +2,566 | -4,402 | -310 | -59,488 |
| 2026-11-24 | +19,356 | +10,510 | -4,102 | +36,252 | +1,785 | +0 | +244 | -5,380 | -5,188 | +53,478 |
| 2026-11-25 | -15,756 | +9,160 | -818 | -19,458 | -15,165 | +0 | -4,000 | +7,533 | -1,112 | -39,616 |
| 2026-11-26 | +25,396 | -62,331 | +1,162 | +33,243 | +3,870 | +0 | - | +15,232 | +9,390 | +25,962 |
| sum | -20,556 | -63,369 | -1,965 | +17,964 | -14,272 | +0 | +3,264 | +17,700 | +2,510 | -58,725 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-13 | 11-16 | 11-17 | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| jm | +0 | +0 | -2,520 | +30,450 | +10,560 | -24,420 | +2,310 | -11,550 | -30,690 | -39,210 | -65,070 | -65,070 |
| sn | +5,590 | +8,270 | +10,890 | -5,320 | -3,760 | -19,540 | -2,420 | +14,420 | -29,500 | -27,110 | -48,480 | -14,510 |
| v | -12,920 | -6,025 | +15,170 | +11,315 | +19,040 | +2,630 | +6,500 | +2,200 | -45,185 | -34,310 | -41,585 | -11,865 |
| pp | +13,050 | -85 | -12,865 | -10,520 | -22,405 | +7,430 | -15,085 | -9,665 | +7,280 | +3,635 | -39,230 | -133,625 |
| a | -5,620 | -23,390 | -8,070 | -1,250 | +3,870 | -8,990 | -290 | +1,370 | +490 | +6,850 | -35,030 | -25,620 |
| zn | +1,025 | +4,550 | +6,050 | +2,550 | +7,550 | -2,450 | -11,625 | +25,925 | -59,725 | -7,125 | -33,275 | +3,175 |
| y | +2,490 | +1,830 | -16,100 | -9,510 | -8,910 | -2,840 | -20 | +520 | +3,940 | -1,200 | -29,800 | -139,850 |
| eb | +5,685 | +2,310 | -12,620 | -8,020 | -5,980 | -2,370 | -8,030 | -5,800 | +4,925 | +2,450 | -27,450 | -5,655 |
| SF | -6,230 | -3,820 | +8,830 | +420 | +3,090 | -5,260 | +3,590 | -5,840 | -2,940 | -10,350 | -18,510 | +11,020 |
| IF | +3,480 | -2,520 | +1,920 | +2,640 | +2,400 | +6,240 | -5,280 | -5,280 | -21,000 | +2,040 | -15,360 | -80,100 |
| fu | +5,420 | +5,710 | -21,360 | -70 | -5,340 | -7,860 | -4,630 | -3,230 | +330 | +16,370 | -14,660 | +43,770 |
| TA | +2,300 | +180 | -3,060 | -2,350 | +1,840 | -5,570 | +1,220 | +5,520 | -6,810 | -6,630 | -13,360 | -86,910 |
| sp | +760 | +5,880 | -5,400 | +60 | +9,920 | +1,520 | -1,940 | -5,940 | -16,160 | +1,640 | -9,660 | +19,860 |
| ss | -2,900 | +550 | +450 | -4,475 | +400 | -375 | -1,600 | -275 | -1,275 | +625 | -8,875 | +8,900 |
| PF | +530 | -100 | +770 | +6,820 | +9,510 | -5,080 | -440 | +6,620 | -8,370 | -17,280 | -7,020 | +74,950 |
| other (29) | +17,185 | -20,330 | -57,875 | +33,230 | +33,255 | +30,020 | +35,955 | +18,180 | +1,985 | +29,325 | +120,930 | +328,855 |
| IH | +1,080 | +960 | -3,120 | +5,040 | +3,780 | +25,140 | -6,960 | +6,660 | -1,920 | +1,860 | +32,520 | +107,640 |
| i | +7,350 | +40,900 | +34,300 | +2,700 | -9,050 | -23,450 | +15,200 | -19,350 | +12,400 | -21,500 | +39,500 | +39,150 |
| pg | +140 | -3,080 | +13,420 | +2,440 | +13,360 | +4,200 | +19,440 | -1,140 | +2,800 | -9,640 | +41,940 | +1,340 |
| ni | -830 | +10,800 | +5,010 | -22,400 | +26,870 | +18,860 | +1,960 | +1,150 | +16,160 | -15,510 | +42,070 | +12,960 |
| SR | +340 | +2,170 | -5,280 | +28,720 | -10,760 | -8,520 | -2,120 | +18,210 | +13,930 | +20,750 | +57,440 | +137,210 |
| cs | +9,940 | +5,590 | +7,700 | +1,990 | +5,300 | +5,310 | +14,940 | +5,410 | +4,420 | -810 | +59,790 | +195,160 |
| cu | +5,900 | +23,800 | +2,300 | +18,200 | +21,600 | -7,700 | -9,700 | +3,550 | +15,200 | -6,100 | +67,050 | +75,550 |
| j | +0 | -350 | +4,750 | -11,700 | -6,700 | +26,750 | +150 | +6,650 | +23,400 | +37,500 | +80,450 | +82,600 |
| al | +38,150 | +37,725 | +14,175 | -42,900 | -4,400 | +2,300 | +35,100 | +2,500 | +27,525 | -14,850 | +95,325 | +322,975 |
| hc | -1,820 | +11,350 | +47,900 | +12,830 | -6,590 | -5,010 | -6,030 | +11,440 | +5,300 | +28,030 | +97,400 | -26,140 |
| all products | +90,095 | +102,875 | +25,365 | +40,890 | +88,450 | +965 | +60,195 | +62,255 | -83,490 | -60,550 | +327,050 | +875,770 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-13 | 11-16 | 11-17 | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | +2,400 | -13,200 | -52,800 | -13,650 | +20,475 | +15,540 | +8,925 | -11,025 | -16,800 | -18,630 | -78,765 |
| fpe | jm | +0 | +0 | +0 | +29,928 | +10,944 | -23,976 | +2,205 | -11,235 | -29,574 | -38,796 | -60,504 |
| fpe | sn | +99 | -2,500 | +1,782 | -7,820 | -11,308 | -11,550 | -1,076 | +8,076 | -16,380 | -12,080 | -52,757 |
| ks_branch | cu | +3,120 | +3,720 | +4,440 | -6,120 | -6,840 | -3,320 | -24,320 | +6,720 | -21,960 | -5,640 | -50,200 |
| china_pairs | pp | +8,032 | +270 | -15,060 | -5,460 | -13,860 | +4,620 | -10,920 | -9,000 | +5,340 | +0 | -36,038 |
| china_pairs | y | +720 | +1,155 | -13,545 | -10,440 | -9,180 | -2,355 | -615 | +480 | +735 | -300 | -33,345 |
| fund_v3 | p | +1,760 | +3,440 | -9,940 | -10,040 | -9,240 | -840 | -7,160 | -1,760 | +7,400 | -2,000 | -28,380 |
| fund_v3 | zn | +0 | +5,850 | -100 | +0 | +12,700 | -1,150 | -8,500 | +21,000 | -54,250 | +750 | -23,700 |
| fpe | cu | +1,050 | +9,595 | -1,235 | +14,630 | -20,700 | -9,900 | -5,250 | +3,020 | -12,420 | -1,380 | -22,590 |
| fund_v3 | SF | -6,260 | -7,460 | +10,020 | +340 | +3,740 | -5,840 | +5,180 | -7,100 | -3,360 | -10,580 | -21,320 |
| fund_v3 | v | -6,680 | -2,000 | +2,820 | +4,270 | +7,990 | +1,120 | +3,150 | +1,010 | -20,580 | -9,620 | -18,520 |
| trading | IF | +5,175 | +210 | +120 | +165 | +300 | +780 | -660 | -8,220 | -16,920 | +750 | -18,300 |
| fund_v3 | eb | +6,390 | +3,080 | -8,970 | -6,780 | -3,910 | -2,160 | -6,560 | -4,870 | +4,000 | +2,010 | -17,770 |
| stat_arb | p | +1,890 | +340 | -4,350 | -1,740 | -9,840 | -1,920 | -6,280 | -2,150 | +6,500 | -140 | -17,690 |
| ks_branch | sn | -624 | +3,840 | +8,592 | -4,256 | +5,216 | -5,216 | -4,272 | +2,176 | -10,496 | -12,024 | -17,064 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -43,395 | -37,230 | -186,650 | -149,470 | -2.42 | -48,415 | 18 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,464 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +9,725 |
| stat_arb | +12,379 |
| fpe | +1,145 |
| all | +44,691 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| agri_event | 18 | 20261125091202_8f0b7b90cc1f.csv | data | 8f0b7b9 | 3 | -1,325 |
| fpe | 2 | 20261125091202_01eab32dfcbf.csv | data | 01eab32 | 6 | +10,740 |
| fund_v3 | 9 | 20261126091151_0712a0472bd7.csv | data | 0712a04 | 1 | -1 |
| stat_arb | 5 | 20261126091151_9f7e9a742805.csv | data | 9f7e9a7 | 1 | +910 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-11-26): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 15 contract(s) (16%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 58 forward day(s), 8 legacy day(s)
merge weights (2026-11-26): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 66 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 62 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, 1 NEW, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 45 day(s), max 9,982 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 11 day(s), max 7,250 CNY, fpe: 5 day(s), max 10,467 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-11-26 05:57 UTC
