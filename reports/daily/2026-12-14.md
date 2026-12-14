# Performance tracker - 2026-12-14   (reconciled through 2026-12-14)

## ALERTS
- VINTAGE agri_event: 8 historical row(s) restated (net +4,775 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261214091452_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-14: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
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
- BACKTEST REVISED: agri_event -- 7 mature row(s) changed since last run (net +5375 CNY, largest 2026-02-24 +47280 -> +50705; first 2026-02-09, last 2026-02-25). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-14: 5 unbenchmarked leg(s), +1955 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-14, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +67,035 | expected (1 x bt -25,014) = -25,014 | gap +92,049
  exec_cost +17,895 (slip +15,940, unbench +1,955) | marking +100,235 | bookdiff +1,860 (carry +0, new +1,860) | intraday +500 | offbook +0 (0 contract(s)) | residual +12,814 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -5,465 is held out of resid
  fees +2,177 | broker residual +0 -> live net +64,858

## Cumulative bridge (live since 2026-08-18, 78 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,200,859 | -125,420 | +125,550 | +105,707 | +2,547 | +1,450 | -5,465 | -25,818 | +1,279,410 | -89,678 | +15,408 | +1,205,140 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 78 | +1,205,140 | 4.25 | -330,281 | 62% |
| live net last-20d | 20 | +511,847 | 7.31 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 78 | +1,205,140 | 4.25 | -330,281 | 62% |
| bt scaled live-to-date | 78 | +1,200,859 | 3.90 | -381,526 | 67% |
| bt scaled last-20d | 20 | +470,471 | 6.30 | -144,056 | 65% | (small sample)
| bt scaled 2026-YTD | 78 | +1,200,859 | 3.90 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| live window (78d) | 35033 | 2030.6 | +103,685 | +3,742 | +99,942 | +0.55 | 378 | +21,735 |
exec-only bps over the window: +0.53; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 54 | 221 | 183.1 | -45,570 | +5,880 | -39,690 | -2.17 |
| rb | 66 | 2824 | 86.2 | +28,315 | +4,235 | +32,550 | +3.78 |
| IF | 37 | 113 | 141.2 | -34,350 | +3,750 | -30,600 | -2.17 |
| hc | 69 | 3078 | 99.3 | -32,255 | +6,925 | -25,330 | -2.55 |
| pg | 37 | 71 | 9.2 | +22,780 | +390 | +23,170 | +25.27 |
| CY | 60 | 440 | 47.7 | +11,762 | +9,138 | +20,900 | +4.38 |
| y | 67 | 484 | 42.1 | +17,995 | +2,795 | +20,790 | +4.94 |
| al | 62 | 928 | 104.7 | +15,700 | +3,862 | +19,562 | +1.87 |
| zn | 58 | 571 | 73.1 | -16,738 | +1,200 | -15,538 | -2.13 |
| pb | 65 | 1401 | 111.2 | +3,962 | +7,712 | +11,675 | +1.05 |
| SF | 70 | 1225 | 36.2 | +10,405 | +1,115 | +11,520 | +3.19 |
| cs | 75 | 1783 | 44.1 | +5,390 | +5,405 | +10,795 | +2.45 |
| bu | 69 | 772 | 35.6 | -12,100 | +1,770 | -10,330 | -2.90 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| SA | 73 | 1465 | 29.1 | +5,640 | +4,620 | +10,260 | +3.52 |
| other (39) | - | 19515 | 912.9 | +13,255 | +62,130 | +75,385 | +0.83 |
| all products | - | 35033 | 2030.6 | +3,742 | +121,678 | +125,420 | +0.62 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,572,135 | +432,656 | +408,811 | forward w=0.8 |
| Fundamental factor | yes | +966,100 | +665,263 | +759,945 | forward w=2 |
| Cross-product pairs | yes | +73,050 | +23,476 | -14,750 | forward w=1.5 |
| Calendar extended pool | yes | +643,815 | +51,719 | +111,456 | forward w=0.25 |
| Chemical fundamental | yes | +527,000 | +69,580 | -6,447 | forward w=1.5 |
| Agriculture event-driven | no | +26,880 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +387,000 | +51,915 | +84,434 | forward w=1 |
| Fund pipeline ensemble | yes | +2,088,929 | -7,403 | +34,076 | forward w=0.1 |
| Outright trend + basis | yes | +565,220 | +24,895 | +39,148 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | +7,220 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | -9,208 | +107,910 | -29,378 | -6,798 | -4,912 | +0 | -5,465 | +2,061 | -21,012 | +0 | +0 | +33,837 | +67,035 |
| sum | +171,004 | +69,140 | -42,938 | +10,855 | +29,625 | +0 | +34,920 | +12,640 | +9,700 | +0 | +1,500 | +28,548 | +324,995 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -34,144 | +105,735 | -10,088 | +2,894 | -8,272 | +0 | - | +3,367 | +4,185 | +63,677 |
| sum | -31,776 | +86,443 | -8,130 | -1,846 | -1,725 | +0 | +4,819 | +22,911 | +8,253 | +78,948 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rb | -1,330 | -7,480 | +510 | -3,520 | +6,620 | -2,000 | +4,320 | -8,890 | -27,750 | -53,820 | -93,340 | +5,570 |
| pp | -20,265 | -22,650 | -5,145 | -3,655 | +4,325 | +1,725 | +9,585 | +1,580 | -2,305 | -9,960 | -46,765 | -185,265 |
| AP | -6,800 | +4,560 | -10,560 | -12,390 | -14,640 | -13,000 | -3,800 | -2,520 | +540 | +12,330 | -46,280 | -16,790 |
| bu | +440 | +630 | +1,200 | -3,020 | -1,850 | -6,540 | +2,420 | +950 | -440 | -13,630 | -19,840 | -58,250 |
| ss | +1,225 | +10,700 | -4,900 | -2,050 | -8,450 | -6,775 | -1,825 | +3,725 | +225 | -8,825 | -16,950 | -3,625 |
| IH | -2,400 | -3,000 | +420 | +1,020 | -2,160 | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -16,800 | +89,280 |
| pg | -11,180 | -10,080 | -1,780 | +640 | +3,480 | -1,440 | -2,120 | +780 | -480 | +5,440 | -16,740 | -18,680 |
| CY | -1,150 | -3,600 | -3,675 | +2,075 | -2,525 | -1,550 | +20,150 | -6,000 | -14,075 | -5,725 | -16,075 | -19,950 |
| y | +540 | -6,520 | -6,150 | -3,970 | +320 | -3,160 | -3,570 | +8,180 | -1,410 | +1,610 | -14,130 | -148,570 |
| SR | -5,590 | -9,680 | +1,750 | -3,440 | -7,800 | -3,960 | +4,980 | +1,940 | -940 | +9,350 | -13,390 | +140,420 |
| i | +1,300 | -17,200 | -4,000 | -3,100 | +1,700 | +1,100 | +0 | +100 | -450 | +7,200 | -13,350 | +17,350 |
| PF | +2,450 | -6,800 | +70 | -510 | -1,640 | +1,770 | +1,140 | +1,510 | -950 | -10,080 | -13,040 | +61,260 |
| br | -1,700 | -3,550 | +1,000 | +2,250 | -750 | -4,000 | -700 | +100 | -600 | -4,950 | -12,900 | -31,975 |
| pb | -700 | -1,500 | +6,400 | -3,850 | +5,050 | -8,300 | -975 | -19,825 | -13,200 | +28,425 | -8,475 | +36,925 |
| l | +25,105 | +10,910 | +12,540 | -16,280 | -21,140 | +7,105 | -30 | +11,735 | +10,810 | -47,655 | -6,900 | +112,760 |
| other (29) | +5,825 | +51,630 | +47,480 | -3,955 | -27,715 | -7,345 | -12,330 | +49,940 | +38,090 | +45,505 | +187,125 | +364,550 |
| MA | +13,300 | +6,220 | +3,090 | -3,660 | -3,900 | +1,810 | -190 | +5,380 | +4,170 | -760 | +25,460 | +37,850 |
| FG | -2,820 | -1,400 | -13,300 | -1,740 | +6,180 | +20,480 | +7,040 | +3,980 | +1,820 | +12,700 | +32,940 | +116,340 |
| p | -1,320 | +9,200 | +3,220 | +9,320 | -2,560 | -7,710 | -640 | +11,890 | +9,950 | +7,850 | +39,200 | +41,620 |
| OI | +7,970 | +18,960 | +4,580 | -25,840 | +1,220 | -1,760 | +25,370 | -6,350 | +14,790 | +2,020 | +40,960 | +26,720 |
| IF | +12,300 | -180 | -960 | +3,300 | +5,640 | +2,820 | +2,460 | +1,380 | +18,120 | +1,920 | +46,800 | -59,880 |
| SF | +2,960 | -790 | +4,640 | +19,430 | +13,380 | +7,020 | -390 | +2,160 | -1,650 | +2,760 | +49,520 | +65,830 |
| sp | +420 | -6,820 | +16,400 | +11,460 | +340 | +22,380 | +8,500 | +11,800 | -29,980 | +15,740 | +50,240 | +65,220 |
| zn | +12,875 | +375 | +2,425 | +975 | -325 | +350 | -150 | -6,475 | +12,000 | +38,800 | +60,850 | +107,850 |
| cu | +1,300 | +9,850 | +6,000 | +13,000 | +13,750 | +22,250 | -12,250 | -15,000 | +19,750 | +8,000 | +66,650 | +167,200 |
| al | +5,825 | -4,875 | -10,625 | -2,350 | +9,300 | +27,000 | -6,225 | +9,275 | +21,350 | +31,550 | +80,225 | +365,650 |
| all products | +38,580 | +16,910 | +50,630 | -29,860 | -24,150 | +47,670 | +44,310 | +67,585 | +46,285 | +67,035 | +324,995 | +1,279,410 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | +1,440 | -7,200 | +0 | -4,500 | +720 | -1,155 | -210 | -7,740 | -25,620 | -67,980 | -112,245 |
| fpe | AP | -6,460 | +4,560 | -10,080 | -11,963 | -15,062 | -12,350 | -3,395 | -2,604 | +564 | +12,878 | -43,912 |
| ks_branch | al | +3,640 | +2,380 | -11,740 | -9,620 | +4,560 | +1,460 | -1,760 | -10,100 | -10,260 | -7,420 | -38,860 |
| fund_v3 | cs | -9,360 | +2,160 | +9,660 | -12,020 | -20,580 | -15,740 | -18,280 | +17,280 | +2,960 | +19,160 | -24,760 |
| fund_v3 | CY | -1,400 | -450 | -6,500 | +2,300 | -4,100 | -4,100 | +13,500 | -4,550 | -11,250 | -5,100 | -21,650 |
| fund_v3 | i | +400 | -10,900 | -2,600 | -1,700 | +1,100 | -4,400 | +2,700 | +200 | -3,200 | -2,700 | -21,100 |
| china_pairs | pp | -10,350 | -10,920 | -5,280 | +1,522 | +8,572 | -2,160 | +4,792 | -4,620 | -3,750 | +2,670 | -19,522 |
| fund_v3 | y | +480 | -5,900 | -3,920 | -5,820 | -580 | -3,720 | +60 | +0 | -980 | +880 | -19,500 |
| ks_branch | hc | -1,696 | +984 | -2,536 | +1,008 | -3,456 | -5,312 | -24 | -1,680 | -3,984 | -1,400 | -18,096 |
| stat_arb | bu | +370 | +1,960 | -1,870 | -2,340 | -1,290 | -5,000 | +2,100 | +400 | -1,140 | -9,420 | -16,230 |
| fund_v3 | SA | +2,080 | +5,360 | -960 | -6,720 | -1,800 | -3,680 | +480 | -2,560 | -1,760 | -4,880 | -14,440 |
| fund_v3 | pg | -6,880 | -7,040 | -840 | +1,400 | +0 | +0 | +0 | +0 | +0 | +0 | -13,360 |
| chem_fund | pp | -9,488 | -10,102 | -3,885 | -1,455 | +1,680 | +1,485 | +3,368 | +2,452 | -300 | +4,035 | -12,210 |
| fund_v3 | lh | +0 | +0 | +160 | -3,520 | -4,320 | -4,000 | -2,400 | -1,920 | +3,840 | +0 | -12,160 |
| fpe | ni | +0 | +0 | -3,515 | -2,185 | -2,261 | -3,000 | -1,440 | +1,440 | +560 | -1,370 | -11,771 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -20,235 | -14,945 | -164,090 | -150,070 | -1.80 | +35 | 30 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,260 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +9,125 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,227 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| fund_v3 | 15 | 20261210091234_9bfee9a54b60.csv | data | 9bfee9a | 2 | +12 |
| stat_arb | 7 | 20261210091234_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -70 |
| agri_event | 28 | 20261214091452_8f0b7b90cc1f.csv | data | 8f0b7b9 | 8 | +4,775 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-14): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 15 contract(s) (19%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 70 forward day(s), 8 legacy day(s)
merge weights (2026-12-14): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 78 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 69 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 29 day(s), max 9,930 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-14 05:57 UTC
