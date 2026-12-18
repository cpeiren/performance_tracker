# Performance tracker - 2026-12-18   (reconciled through 2026-12-18)

## ALERTS
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-18: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- SLIPPAGE 2026-12-18: 5 unbenchmarked leg(s), +562 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-18, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +13,890 | expected (1.6 x bt -59,692) = -95,507 | gap +109,397
  exec_cost +5,612 (slip +5,050, unbench +562) | marking +53,030 | bookdiff -3,500 (carry +2,532, new -6,032) | intraday -5,496 | offbook +0 (0 contract(s)) | residual +89,368 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -18,392 is held out of resid
  fees +2,717 | broker residual +0 -> live net +11,173

## Cumulative bridge (live since 2026-08-18, 82 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,132,760 | -147,608 | +18,580 | +106,574 | -11,179 | +1,450 | -18,392 | +101,589 | +1,183,775 | -102,835 | +15,484 | +1,096,424 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 82 | +1,096,424 | 3.74 | -330,281 | 61% |
| live net last-20d | 20 | +252,725 | 3.57 | -212,549 | 70% | (small sample)
| live net 2026-YTD | 82 | +1,096,424 | 3.74 | -330,281 | 61% |
| bt scaled live-to-date | 82 | +1,132,760 | 3.45 | -381,526 | 65% |
| bt scaled last-20d | 20 | +341,505 | 4.19 | -144,056 | 60% | (small sample)
| bt scaled 2026-YTD | 82 | +1,132,760 | 3.45 | -381,526 | 65% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| live window (82d) | 40507 | 2320.7 | +123,130 | -8,765 | +131,895 | +0.57 | 411 | +24,478 |
exec-only bps over the window: +0.61; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 57 | 248 | 205.0 | -48,240 | +6,420 | -41,820 | -2.04 |
| IF | 39 | 134 | 165.7 | -33,000 | +3,930 | -29,070 | -1.75 |
| rb | 70 | 3246 | 98.6 | +22,785 | +3,685 | +26,470 | +2.68 |
| CY | 64 | 484 | 52.3 | +13,488 | +10,462 | +23,950 | +4.58 |
| y | 71 | 544 | 47.0 | +19,015 | +3,585 | +22,600 | +4.81 |
| pb | 69 | 1572 | 124.3 | +10,288 | +12,138 | +22,425 | +1.80 |
| pg | 40 | 79 | 10.0 | +20,480 | +950 | +21,430 | +21.40 |
| zn | 62 | 816 | 101.5 | -24,688 | +4,062 | -20,625 | -2.03 |
| hc | 73 | 3331 | 107.2 | -28,680 | +10,830 | -17,850 | -1.66 |
| pp | 76 | 652 | 28.8 | +15,570 | +980 | +16,550 | +5.75 |
| al | 65 | 983 | 109.9 | +10,525 | +5,338 | +15,862 | +1.44 |
| SA | 77 | 1910 | 38.0 | +4,270 | +8,650 | +12,920 | +3.40 |
| ru | 58 | 222 | 43.0 | +10,500 | +925 | +11,425 | +2.66 |
| FG | 81 | 2062 | 36.7 | +3,000 | +8,060 | +11,060 | +3.01 |
| SF | 74 | 1476 | 43.4 | +9,100 | +1,850 | +10,950 | +2.52 |
| other (40) | - | 22748 | 1109.2 | -13,178 | +74,508 | +61,330 | +0.55 |
| all products | - | 40507 | 2320.7 | -8,765 | +156,372 | +147,608 | +0.64 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,564,530 | +391,663 | +412,058 | forward w=0.8 |
| Fundamental factor | yes | +953,599 | +511,261 | +664,583 | forward w=2 |
| Cross-product pairs | yes | +75,565 | +34,935 | +5,156 | forward w=1.5 |
| Calendar extended pool | yes | +654,860 | +56,578 | +64,193 | forward w=0.25 |
| Chemical fundamental | yes | +536,790 | +98,391 | +12,554 | forward w=1.5 |
| Agriculture event-driven | no | +53,760 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +392,378 | +61,092 | +109,688 | forward w=1 |
| Fund pipeline ensemble | yes | +2,244,800 | +19,108 | +46,757 | forward w=0.1 |
| Outright trend + basis | yes | +624,865 | +72,869 | +80,769 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,530 | named by no book that day or the day before |
| trading bucket | - | - | - | -67,287 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | -7,379 | -16,192 | -3,120 | -3,294 | +29,700 | +0 | -18,392 | +27,802 | +25,976 | +0 | -210 | -21,001 | +13,890 |
| sum | +145,214 | +4,608 | -25,035 | -41,355 | +43,090 | +0 | +32,024 | +28,695 | +22,461 | +0 | +1,290 | -57,893 | +153,100 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +37,395 | +117,023 | +5,784 | -2,620 | -13,740 | +0 | - | +14,362 | -9,204 | +149,001 |
| sum | -13,421 | +100,638 | +3,533 | -53,785 | -25,137 | +0 | +26,160 | +21,117 | +14,780 | +73,884 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pg | +3,480 | -1,440 | -2,120 | +780 | -480 | +4,460 | +0 | -9,080 | -25,540 | -37,740 | -67,680 | -92,020 |
| zn | -325 | +350 | -150 | -6,475 | +12,000 | +17,725 | +29,475 | -30,500 | -48,550 | -35,725 | -62,175 | +1,475 |
| hc | -17,260 | -5,830 | -1,510 | +1,200 | +14,680 | +23,560 | +1,790 | -28,720 | -1,750 | -26,680 | -40,520 | -53,890 |
| rb | +6,620 | -2,000 | +4,320 | -8,890 | -27,750 | -45,780 | -2,600 | +32,650 | -1,380 | +8,130 | -36,680 | +50,410 |
| j | -15,600 | +4,000 | -700 | +550 | -250 | +1,250 | +600 | -4,300 | +3,500 | -16,300 | -27,250 | +95,700 |
| AP | -14,640 | -13,000 | -3,800 | -2,520 | +540 | +9,360 | -6,040 | -11,620 | +1,820 | +21,000 | -18,900 | -14,600 |
| IH | -2,160 | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -9,540 | -4,980 | +720 | +10,680 | -15,960 | +86,160 |
| UR | -560 | +120 | -2,360 | +980 | -680 | -2,560 | -2,140 | +380 | +260 | -5,320 | -11,880 | -5,120 |
| CY | -2,525 | -1,550 | +20,150 | -6,000 | -14,075 | +1,225 | -7,325 | -1,025 | +0 | +800 | -10,325 | -20,550 |
| SR | -7,800 | -3,960 | +4,980 | +1,940 | -940 | +7,600 | -5,870 | -21,630 | +8,020 | +10,490 | -7,170 | +129,680 |
| lc | +0 | +0 | +0 | +0 | +0 | +0 | -360 | -3,300 | -2,220 | -1,260 | -7,140 | -7,140 |
| bu | -1,850 | -6,540 | +2,420 | +950 | -440 | -10,690 | -9,490 | +7,470 | +17,880 | -6,830 | -7,120 | -46,280 |
| pb | +5,050 | -8,300 | -975 | -19,825 | -13,200 | +26,625 | +17,225 | -6,950 | -31,925 | +25,600 | -6,675 | +39,075 |
| ss | -8,450 | -6,775 | -1,825 | +3,725 | +225 | -5,725 | -5,100 | +2,425 | +8,750 | +6,500 | -6,250 | +12,050 |
| eb | +1,185 | -3,130 | +7,580 | -325 | +1,875 | -20,610 | -35 | +2,805 | +1,105 | +3,385 | -6,165 | -1,850 |
| other (30) | -2,460 | +25,585 | -11,860 | +69,075 | +27,055 | +2,005 | +11,100 | -430 | -30,475 | +27,305 | +116,900 | +469,825 |
| p | -2,560 | -7,710 | -640 | +11,890 | +9,950 | +5,480 | +2,360 | -3,070 | +37,590 | -31,970 | +21,320 | +44,160 |
| TA | -980 | -3,070 | -150 | -130 | -3,660 | +17,100 | +4,140 | -100 | +6,680 | +2,660 | +22,490 | -65,580 |
| IF | +5,640 | +2,820 | +2,460 | +1,380 | +18,120 | +1,080 | -6,420 | +2,940 | -1,440 | -3,360 | +23,220 | -69,000 |
| jm | +23,250 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +23,250 | -40,230 |
| sp | +340 | +22,380 | +8,500 | +11,800 | -29,980 | +11,660 | +5,140 | +7,180 | -14,080 | +5,680 | +28,620 | +65,060 |
| OI | +1,220 | -1,760 | +25,370 | -6,350 | +14,790 | +2,680 | +900 | +8,710 | -7,880 | -7,230 | +30,450 | +21,880 |
| cu | +13,750 | +22,250 | -12,250 | -15,000 | +19,750 | +8,250 | +6,700 | +13,900 | -16,450 | -8,450 | +32,450 | +163,150 |
| l | -21,140 | +7,105 | -30 | +11,735 | +10,810 | -39,225 | -7,580 | +14,870 | +42,665 | +29,340 | +48,550 | +200,485 |
| pp | +4,325 | +1,725 | +9,585 | +1,580 | -2,305 | -5,220 | -4,715 | +935 | +15,195 | +33,160 | +54,265 | -135,950 |
| al | +9,300 | +27,000 | -6,225 | +9,275 | +21,350 | +20,850 | +10,350 | -4,000 | -14,450 | +10,025 | +83,475 | +356,875 |
| all products | -24,150 | +47,670 | +44,310 | +67,585 | +46,285 | +22,340 | +22,565 | -35,440 | -51,955 | +13,890 | +153,100 | +1,183,775 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | zn | -900 | +0 | +2,600 | -2,650 | +10,100 | +5,700 | +32,600 | -7,040 | -45,760 | -45,120 | -50,470 |
| china_pairs | rb | +720 | -1,155 | -210 | -7,740 | -25,620 | -49,440 | -7,830 | +30,624 | +3,024 | +10,032 | -47,595 |
| fund_v3 | pg | +0 | +0 | +0 | +0 | +0 | +0 | +0 | -6,144 | -13,376 | -20,800 | -40,320 |
| ks_ext | IH | -405 | -45 | +3,120 | +4,335 | -3,120 | -8,190 | -4,635 | -22,200 | +768 | -480 | -30,852 |
| china_pairs | l | -7,358 | -2,400 | -3,600 | -540 | +3,375 | -10,080 | +0 | +0 | -3,192 | -1,392 | -25,186 |
| stat_arb | pg | +1,880 | -1,440 | -2,120 | +1,180 | -480 | +4,460 | +4,040 | -2,656 | -9,344 | -19,520 | -24,000 |
| fund_v3 | CY | -4,100 | -4,100 | +13,500 | -4,550 | -11,250 | +600 | -8,500 | -240 | +400 | -2,720 | -20,960 |
| ks_branch | hc | -3,456 | -5,312 | -24 | -1,680 | -3,984 | +2,056 | -2,968 | +2,291 | +5,248 | -11,930 | -19,758 |
| ks_branch | p | -1,280 | +1,440 | +6,240 | -1,760 | -1,296 | +6,192 | +896 | -5,120 | -3,072 | -20,890 | -18,650 |
| fpe | AP | -15,062 | -12,350 | -3,395 | -2,604 | +564 | +9,776 | -7,068 | -12,218 | +1,955 | +22,080 | -18,321 |
| ks_ext | IF | +1,320 | +6,360 | +930 | +2,550 | +2,430 | +0 | +765 | -27,408 | -1,440 | -3,360 | -17,853 |
| fund_v3 | cs | -20,580 | -15,740 | -18,280 | +17,280 | +2,960 | +13,400 | +5,940 | +1,152 | +512 | -3,200 | -16,556 |
| trading | pb | -4,548 | -232 | +8 | -1,191 | -59 | -789 | -2,181 | -110 | -6,185 | -696 | -15,983 |
| china_pairs | MA | -990 | +750 | -1,200 | -300 | -1,470 | +4,140 | +2,100 | -2,064 | -8,208 | -6,912 | -14,154 |
| chem_fund | bu | -330 | -2,865 | +2,520 | +480 | -105 | -1,830 | -1,935 | -840 | -3,336 | -4,728 | -12,969 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | +5,645 | +97,230 | -137,810 | -149,670 | -0.63 | +4,130 | 34 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,278 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +9,525 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,609 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| agri_event | 30 | 20261216090859_8f0b7b90cc1f.csv | data | 8f0b7b9 | 10 | +400 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| fund_v3 | 17 | 20261217090657_9bfee9a54b60.csv | data | 9bfee9a | 5 | +2 |
| stat_arb | 8 | 20261217090657_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -3,872 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-18): 100% of held notional benchmarked (1 contract(s) unbenchmarked); 15 contract(s) (18%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 74 forward day(s), 8 legacy day(s)
merge weights (2026-12-18): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 82 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 71 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 30 day(s), max 9,930 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-18 05:58 UTC
