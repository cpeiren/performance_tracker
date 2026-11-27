# Performance tracker - 2026-11-27   (reconciled through 2026-11-27)

## ALERTS
- VINTAGE fund_v3: 1 historical row(s) restated (net -14 CNY, cause data, commit 0712a04) -- kept as vintages/fund_v3/20261127091051_0712a0472bd7.csv; the bridge keeps the as-shipped pins
- VINTAGE stat_arb: 216 historical row(s) restated (net +31,548 CNY, cause data, commit 9f7e9a7) -- kept as vintages/stat_arb/20261127091051_9f7e9a742805.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-11-27: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: stat_arb current history differs from pinned as-shipped values on 20 new live-window day(s) (max |diff| 9328 CNY, first 2026-10-26); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- BACKTEST REVISED: stat_arb -- 150 mature row(s) changed since last run (net +20111 CNY, largest 2026-07-06 -5863 -> +10052; first 2026-01-05, last 2026-08-17). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-11-27: 3 unbenchmarked leg(s), -90 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-11-27, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +148,165 | expected (1 x bt +102,085) = +102,085 | gap +46,080
  exec_cost +8,075 (slip +8,165, unbench -90) | marking +36,200 | bookdiff -50 (carry -1,500, new +1,450) | intraday +0 | offbook +0 (0 contract(s)) | residual +2,200 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +15,805 is held out of resid
  fees +1,679 | broker residual +0 -> live net +146,486

## Cumulative bridge (live since 2026-08-18, 67 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +971,757 | -87,922 | -4,535 | +89,807 | -4,008 | -50 | +15,805 | -27,054 | +953,800 | -70,722 | +15,317 | +898,395 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 67 | +898,395 | 3.44 | -330,281 | 58% |
| live net last-20d | 20 | +587,060 | 7.08 | -212,549 | 65% | (small sample)
| live net 2026-YTD | 67 | +898,395 | 3.44 | -330,281 | 58% |
| bt scaled live-to-date | 67 | +971,757 | 3.49 | -381,526 | 66% |
| bt scaled last-20d | 20 | +686,223 | 8.00 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 67 | +971,757 | 3.49 | -381,526 | 66% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-16 | 540 | 42.9 | +14,910 | +13,128 | +1,782 | +3.92 | 8 | +28 |
| 2026-11-17 | 436 | 22.5 | -3,665 | -7,090 | +3,425 | -1.67 | 4 | -48 |
| 2026-11-18 | 689 | 27.1 | -5,590 | -6,510 | +920 | -2.45 | 3 | +1,895 |
| 2026-11-19 | 504 | 26.6 | -12,410 | -12,082 | -328 | -4.71 | 2 | +55 |
| 2026-11-20 | 485 | 23.4 | +18,405 | +17,610 | +795 | +7.95 | 2 | -25 |
| 2026-11-23 | 297 | 17.1 | -4,770 | -4,665 | -105 | -2.83 | 3 | +48 |
| 2026-11-24 | 287 | 23.9 | -9,365 | -9,605 | +240 | -4.23 | 5 | -85 |
| 2026-11-25 | 622 | 26.9 | -9,420 | -8,445 | -975 | -4.21 | 4 | +245 |
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| live window (67d) | 27049 | 1632.0 | +70,050 | -7,565 | +77,615 | +0.46 | 299 | +17,872 |
exec-only bps over the window: +0.51; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 45 | 180 | 149.1 | -32,790 | +5,490 | -27,300 | -1.83 |
| IF | 27 | 90 | 114.0 | -28,560 | +3,120 | -25,440 | -2.23 |
| hc | 59 | 2376 | 77.1 | -27,860 | +5,780 | -22,080 | -2.86 |
| CY | 50 | 375 | 40.9 | +14,375 | +7,050 | +21,425 | +5.24 |
| pg | 34 | 65 | 8.5 | +20,750 | +290 | +21,040 | +24.74 |
| al | 54 | 769 | 88.8 | +16,812 | +3,412 | +20,225 | +2.28 |
| rb | 56 | 2158 | 66.0 | +14,645 | +1,970 | +16,615 | +2.52 |
| zn | 49 | 518 | 66.8 | -16,712 | +1,350 | -15,362 | -2.30 |
| y | 57 | 398 | 34.9 | +10,360 | +2,440 | +12,800 | +3.66 |
| bu | 59 | 657 | 30.7 | -13,955 | +1,630 | -12,325 | -4.01 |
| SA | 63 | 1090 | 21.7 | +6,930 | +4,030 | +10,960 | +5.04 |
| cu | 31 | 140 | 74.0 | +9,925 | +725 | +10,650 | +1.44 |
| pb | 55 | 1202 | 95.9 | +5,025 | +5,375 | +10,400 | +1.08 |
| SF | 60 | 711 | 21.2 | +7,900 | +1,205 | +9,105 | +4.30 |
| FG | 66 | 1317 | 23.7 | +2,090 | +6,750 | +8,840 | +3.73 |
| other (39) | - | 15003 | 718.6 | +3,500 | +44,870 | +48,370 | +0.67 |
| all products | - | 27049 | 1632.0 | -7,565 | +95,488 | +87,922 | +0.54 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,274,740 | +194,740 | +238,399 | forward w=0.8 |
| Fundamental factor | yes | +999,148 | +731,563 | +693,265 | forward w=2 |
| Cross-product pairs | yes | +83,860 | +39,691 | +4,090 | forward w=1.5 |
| Calendar extended pool | yes | +677,620 | +60,171 | +93,501 | forward w=0.25 |
| Chemical fundamental | yes | +515,310 | +52,046 | -30,042 | forward w=1.5 |
| Agriculture event-driven | no | -4,030 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +320,914 | -14,172 | +35,794 | forward w=1 |
| Fund pipeline ensemble | yes | +2,199,751 | +2,151 | +33,934 | forward w=0.1 |
| Outright trend + basis | yes | +549,050 | +16,810 | +27,458 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +3,240 | named by no book that day or the day before |
| trading bucket | - | - | - | +3,385 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 | +42,372 | +44,060 | -4,905 | +3,780 | +9,698 | +0 | -9,495 | +21,178 | +3,188 | +0 | +0 | -7,000 | +102,875 |
| 2026-11-17 | +40,840 | +8,880 | -6,218 | -1,909 | -3,375 | +0 | -13,180 | +12,305 | -15,038 | +0 | +0 | +3,059 | +25,365 |
| 2026-11-18 | -42,252 | +43,890 | +8,482 | +6,179 | -2,985 | +0 | +4,010 | +14,961 | -5,422 | +0 | +0 | +14,027 | +40,890 |
| 2026-11-19 | +1,716 | +131,140 | +22,200 | +7,641 | -17,880 | +0 | -5,440 | -58,952 | -6,205 | +0 | +0 | +14,230 | +88,450 |
| 2026-11-20 | +10,400 | -24,460 | +11,348 | +35,759 | +1,958 | +0 | +4,215 | -37,628 | +3,755 | +0 | +0 | -4,381 | +965 |
| 2026-11-23 | +6,956 | +40,930 | -5,108 | -9,127 | -382 | +0 | +1,350 | +27,163 | +175 | +0 | +465 | -2,227 | +60,195 |
| 2026-11-24 | +39,456 | +47,220 | +4,252 | +17,995 | +810 | +0 | -11,925 | +2,664 | -10,398 | +0 | +0 | -27,820 | +62,255 |
| 2026-11-25 | -20,452 | -1,140 | -15,930 | -6,976 | -5,145 | +0 | -1,030 | -26,584 | +868 | +0 | +190 | -7,290 | -83,490 |
| 2026-11-26 | -22,456 | -78,850 | -4,598 | -23,481 | +14,992 | +0 | -8,360 | -14,846 | +13,650 | +0 | +0 | -6,737 | -130,685 |
| 2026-11-27 | +57,460 | +29,650 | -9,780 | +6,559 | +5,640 | +0 | +15,805 | +42,561 | +19,540 | +0 | +0 | -19,270 | +148,165 |
| sum | +114,040 | +241,320 | -255 | +36,419 | +3,330 | +0 | -24,050 | -17,180 | +4,113 | +0 | +655 | -43,407 | +314,985 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-16 | +32,344 | -15,894 | -248 | +2,479 | +13,995 | +0 | -12,710 | +440 | +1,990 | +22,396 |
| 2026-11-17 | -26,696 | -22,456 | -5,460 | -224 | +4,868 | +0 | +8,546 | -7,176 | -252 | -48,850 |
| 2026-11-18 | -1,864 | +30,364 | +8,272 | +3,881 | -11,250 | +0 | +875 | +887 | +5,092 | +36,258 |
| 2026-11-19 | +11,768 | -56,964 | -1,770 | -1,804 | +13,560 | +0 | +10,834 | -837 | -7,542 | -32,755 |
| 2026-11-20 | +8,180 | +5,493 | -5,160 | +22,800 | -4,792 | +0 | -7,820 | +25,556 | +4,528 | +48,784 |
| 2026-11-23 | -32,832 | +30,029 | +3,195 | -51,547 | -6,188 | +0 | +2,566 | -4,402 | -310 | -59,488 |
| 2026-11-24 | +19,356 | +10,510 | -4,102 | +36,252 | +1,785 | +0 | +244 | -5,380 | -5,188 | +53,478 |
| 2026-11-25 | -15,756 | +9,160 | -818 | -19,458 | -15,165 | +0 | -6,589 | +7,533 | -1,112 | -42,205 |
| 2026-11-26 | -15,384 | -38,573 | +3,840 | +11,873 | -2,040 | +0 | +11,230 | +7,113 | +7,862 | -14,078 |
| 2026-11-27 | +49,308 | +19,865 | -7,620 | -12,169 | -9,240 | +0 | - | +5,083 | +4,318 | +49,545 |
| sum | +28,424 | -28,466 | -9,870 | -7,916 | -14,468 | +0 | +7,176 | +28,819 | +9,385 | +13,084 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-16 | 11-17 | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| jm | +0 | -2,520 | +30,450 | +10,560 | -24,420 | +2,310 | -11,550 | -30,690 | -25,110 | -9,300 | -60,270 | -60,270 |
| pp | -85 | -12,865 | -10,520 | -22,405 | +7,430 | -15,085 | -9,665 | +7,280 | +3,860 | +205 | -51,850 | -133,195 |
| IF | -2,520 | +1,920 | +2,640 | +2,400 | +6,240 | -5,280 | -5,280 | -21,000 | -2,340 | -12,360 | -35,580 | -96,840 |
| y | +1,830 | -16,100 | -9,510 | -8,910 | -2,840 | -20 | +520 | +3,940 | -1,650 | +3,760 | -28,980 | -136,540 |
| v | -6,025 | +15,170 | +11,315 | +19,040 | +2,630 | +6,500 | +2,200 | -45,185 | -33,385 | -385 | -28,125 | -11,325 |
| eb | +2,310 | -12,620 | -8,020 | -5,980 | -2,370 | -8,030 | -5,800 | +4,925 | +3,430 | +7,665 | -24,490 | +2,990 |
| a | -23,390 | -8,070 | -1,250 | +3,870 | -8,990 | -290 | +1,370 | +490 | +8,070 | +4,320 | -23,870 | -20,080 |
| rb | -11,240 | -49,560 | -10,360 | +39,310 | +29,820 | +7,060 | -1,520 | -7,970 | -5,860 | -12,830 | -23,150 | +104,420 |
| fu | +5,710 | -21,360 | -70 | -5,340 | -7,860 | -4,630 | -3,230 | +330 | +14,070 | +3,220 | -19,160 | +44,690 |
| sp | +5,880 | -5,400 | +60 | +9,920 | +1,520 | -1,940 | -5,940 | -16,160 | +1,140 | -6,520 | -17,440 | +12,840 |
| TA | +180 | -3,060 | -2,350 | +1,840 | -5,570 | +1,220 | +5,520 | -6,810 | -4,330 | -3,820 | -17,180 | -88,430 |
| sn | +8,270 | +10,890 | -5,320 | -3,760 | -19,540 | -2,420 | +14,420 | -29,500 | -35,700 | +50,820 | -11,840 | +27,720 |
| FG | -6,600 | -21,140 | +5,700 | +1,280 | -4,020 | -1,300 | +160 | +1,300 | +11,580 | +1,340 | -11,700 | +86,960 |
| PF | -100 | +770 | +6,820 | +9,510 | -5,080 | -440 | +6,620 | -8,370 | -11,710 | -4,950 | -6,930 | +75,570 |
| SF | -3,820 | +8,830 | +420 | +3,090 | -5,260 | +3,590 | -5,840 | -2,940 | -2,390 | -1,890 | -6,210 | +17,090 |
| other (29) | +46,415 | +26,275 | -34,945 | +21,260 | +23,390 | +67,290 | +25,125 | +46,645 | -72,640 | -40,025 | +108,790 | +294,500 |
| IH | +960 | -3,120 | +5,040 | +3,780 | +25,140 | -6,960 | +6,660 | -1,920 | +2,520 | -1,920 | +30,180 | +106,380 |
| zn | +4,550 | +6,050 | +2,550 | +7,550 | -2,450 | -11,625 | +25,925 | -59,725 | -26,175 | +89,475 | +36,125 | +73,600 |
| pg | -3,080 | +13,420 | +2,440 | +13,360 | +4,200 | +19,440 | -1,140 | +2,800 | -11,020 | -1,880 | +38,540 | -1,920 |
| l | +170 | +6,185 | +3,060 | -5,725 | +1,615 | -1,635 | -2,210 | +4,420 | +22,775 | +13,230 | +41,885 | +105,790 |
| i | +40,900 | +34,300 | +2,700 | -9,050 | -23,450 | +15,200 | -19,350 | +12,400 | -16,100 | +7,550 | +45,100 | +52,100 |
| cs | +5,590 | +7,700 | +1,990 | +5,300 | +5,310 | +14,940 | +5,410 | +4,420 | -4,360 | +4,560 | +50,860 | +196,170 |
| SR | +2,170 | -5,280 | +28,720 | -10,760 | -8,520 | -2,120 | +18,210 | +13,930 | +19,140 | +14,690 | +70,180 | +150,290 |
| cu | +23,800 | +2,300 | +18,200 | +21,600 | -7,700 | -9,700 | +3,550 | +15,200 | -9,350 | +21,250 | +79,150 | +93,550 |
| j | -350 | +4,750 | -11,700 | -6,700 | +26,750 | +150 | +6,650 | +23,400 | +24,000 | +16,200 | +83,150 | +85,300 |
| hc | +11,350 | +47,900 | +12,830 | -6,590 | -5,010 | -6,030 | +11,440 | +5,300 | +20,850 | +5,760 | +97,800 | -27,560 |
| all products | +102,875 | +25,365 | +40,890 | +88,450 | +965 | +60,195 | +62,255 | -83,490 | -130,685 | +148,165 | +314,985 | +953,800 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-16 | 11-17 | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | -13,200 | -52,800 | -13,650 | +20,475 | +15,540 | +8,925 | -11,025 | -16,800 | -12,960 | -10,080 | -85,575 |
| fpe | jm | +0 | +0 | +29,928 | +10,944 | -23,976 | +2,205 | -11,235 | -29,574 | -23,850 | -9,300 | -54,858 |
| china_pairs | pp | +270 | -15,060 | -5,460 | -13,860 | +4,620 | -10,920 | -9,000 | +5,340 | +0 | +0 | -44,070 |
| trading | IF | +210 | +120 | +165 | +300 | +780 | -660 | -8,220 | -16,920 | -390 | -17,190 | -41,805 |
| ks_branch | cu | +3,720 | +4,440 | -6,120 | -6,840 | -3,320 | -24,320 | +6,720 | -21,960 | -8,360 | +18,960 | -37,080 |
| china_pairs | y | +1,155 | -13,545 | -10,440 | -9,180 | -2,355 | -615 | +480 | +735 | -75 | -2,145 | -35,985 |
| fpe | sn | -2,500 | +1,782 | -7,820 | -11,308 | -11,550 | -1,076 | +8,076 | -16,380 | -15,740 | +22,446 | -34,070 |
| fund_v3 | p | +3,440 | -9,940 | -10,040 | -9,240 | -840 | -7,160 | -1,760 | +7,400 | -1,200 | +2,380 | -26,960 |
| fund_v3 | SF | -7,460 | +10,020 | +340 | +3,740 | -5,840 | +5,180 | -7,100 | -3,360 | -5,060 | -13,380 | -22,920 |
| fpe | cu | +9,595 | -1,235 | +14,630 | -20,700 | -9,900 | -5,250 | +3,020 | -12,420 | -2,970 | +2,445 | -22,785 |
| trading | IH | -930 | +120 | +180 | +135 | +4,485 | -4,440 | -9,795 | +2,910 | +480 | -14,820 | -21,675 |
| fund_v3 | FG | -4,480 | -12,960 | +8,320 | +4,200 | -7,600 | -4,240 | -7,080 | +3,080 | +640 | +40 | -20,080 |
| trading | al | +845 | -308 | -3,040 | -380 | +378 | +450 | -7,440 | -735 | -1,930 | -6,080 | -18,240 |
| fund_v3 | PF | +20 | -1,460 | +4,480 | +4,800 | -3,300 | -200 | +6,120 | -7,560 | -11,160 | -7,680 | -15,940 |
| ks_branch | zn | +1,700 | +3,720 | +1,960 | -300 | -4,580 | -5,200 | +2,580 | +440 | -10,980 | -5,200 | -15,860 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -46,370 | -40,155 | -189,625 | -149,470 | -2.70 | -23,595 | 19 | 100% |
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
| stat_arb | +17,968 |
| fpe | +1,145 |
| all | +50,280 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| agri_event | 18 | 20261125091202_8f0b7b90cc1f.csv | data | 8f0b7b9 | 3 | -1,325 |
| fpe | 2 | 20261125091202_01eab32dfcbf.csv | data | 01eab32 | 6 | +10,740 |
| fund_v3 | 10 | 20261127091051_0712a0472bd7.csv | data | 0712a04 | 1 | -14 |
| stat_arb | 6 | 20261127091051_9f7e9a742805.csv | data | 9f7e9a7 | 216 | +31,548 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-11-27): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 13 contract(s) (17%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 59 forward day(s), 8 legacy day(s)
merge weights (2026-11-27): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 67 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 62 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, 20 NEW, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 11 day(s), max 7,250 CNY, fpe: 5 day(s), max 10,467 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-11-27 05:57 UTC
