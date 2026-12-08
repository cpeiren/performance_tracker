# Performance tracker - 2026-12-08   (reconciled through 2026-12-08)

## ALERTS
- VINTAGE agri_event: 5 historical row(s) restated (net +0 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261208090656_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 3 historical row(s) restated (net +79 CNY, cause code, commit 9bfee9a) -- kept as vintages/fund_v3/20261208090656_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-08: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 2 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-02); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- BACKTEST REVISED: agri_event -- 4 mature row(s) changed since last run (net -150 CNY, largest 2026-02-09 -7100 -> -7350; first 2026-01-06, last 2026-03-30). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-08: 13 unbenchmarked leg(s), +312 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-08, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +58,160 | expected (1 x bt +38,522) = +38,522 | gap +19,638
  exec_cost +8,908 (slip +8,595, unbench +312) | marking +27,320 | bookdiff +0 (carry +0, new +0) | intraday +0 | offbook +0 (0 contract(s)) | residual +3,036 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -1,810 is held out of resid
  fees +1,650 | broker residual +0 -> live net +56,510

## Cumulative bridge (live since 2026-08-18, 74 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,057,089 | -102,915 | +44,565 | +103,847 | +2,047 | +1,450 | -1,810 | -39,588 | +1,064,685 | -82,383 | +15,383 | +997,686 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 74 | +997,686 | 3.66 | -330,281 | 59% |
| live net last-20d | 20 | +676,564 | 8.70 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 74 | +997,686 | 3.66 | -330,281 | 59% |
| bt scaled live-to-date | 74 | +1,057,089 | 3.57 | -381,526 | 66% |
| bt scaled last-20d | 20 | +731,576 | 8.48 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 74 | +1,057,089 | 3.57 | -381,526 | 66% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-25 | 622 | 26.9 | -9,420 | -8,445 | -975 | -4.21 | 4 | +245 |
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| live window (74d) | 31960 | 1869.6 | +83,710 | -10,790 | +94,500 | +0.48 | 356 | +19,205 |
exec-only bps over the window: +0.54; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 50 | 207 | 171.6 | -44,190 | +5,100 | -39,090 | -2.28 |
| IF | 33 | 104 | 130.7 | -36,630 | +3,630 | -33,000 | -2.52 |
| rb | 62 | 2592 | 79.3 | +24,715 | +4,695 | +29,410 | +3.71 |
| pg | 36 | 69 | 8.9 | +22,310 | +330 | +22,640 | +25.33 |
| al | 59 | 824 | 94.4 | +19,200 | +3,350 | +22,550 | +2.39 |
| hc | 65 | 2829 | 91.6 | -27,095 | +6,875 | -20,220 | -2.21 |
| CY | 56 | 426 | 46.2 | +11,425 | +8,650 | +20,075 | +4.34 |
| zn | 55 | 550 | 70.6 | -16,825 | +1,212 | -15,612 | -2.21 |
| y | 63 | 462 | 40.3 | +11,230 | +2,870 | +14,100 | +3.50 |
| pb | 61 | 1354 | 107.6 | +3,525 | +7,625 | +11,150 | +1.04 |
| SF | 67 | 1203 | 35.5 | +9,895 | +1,185 | +11,080 | +3.12 |
| bu | 65 | 747 | 34.5 | -12,075 | +1,755 | -10,320 | -2.99 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| SA | 69 | 1354 | 27.0 | +5,930 | +4,270 | +10,200 | +3.78 |
| cs | 71 | 1386 | 34.5 | +3,175 | +5,380 | +8,555 | +2.48 |
| other (39) | - | 17711 | 822.0 | +5,070 | +56,028 | +61,098 | +0.74 |
| all products | - | 31960 | 1869.6 | -10,790 | +113,705 | +102,915 | +0.55 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,502,485 | +376,936 | +370,939 | forward w=0.8 |
| Fundamental factor | yes | +930,134 | +593,212 | +626,955 | forward w=2 |
| Cross-product pairs | yes | +97,925 | +60,788 | +37,308 | forward w=1.5 |
| Calendar extended pool | yes | +602,400 | +41,366 | +102,330 | forward w=0.25 |
| Chemical fundamental | yes | +504,400 | +35,680 | -31,782 | forward w=1.5 |
| Agriculture event-driven | no | -47,490 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +377,695 | +42,610 | +78,174 | forward w=1 |
| Fund pipeline ensemble | yes | +1,890,060 | -27,290 | +3,536 | forward w=0.1 |
| Outright trend + basis | yes | +605,490 | +45,030 | +61,810 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -40,101 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 | -20,452 | -1,140 | -15,930 | -6,976 | -5,145 | +0 | -1,030 | -26,584 | +868 | +0 | +190 | -7,290 | -83,490 |
| 2026-11-26 | -22,456 | -78,850 | -4,598 | -23,481 | +14,992 | +0 | -8,360 | -14,846 | +13,650 | +0 | +0 | -6,737 | -130,685 |
| 2026-11-27 | +17,776 | +8,300 | -5,618 | +18,912 | +10,568 | +0 | +13,695 | +29,446 | +23,818 | +0 | +0 | -25,753 | +91,145 |
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +81,800 | -8,650 | +8,580 | -5,424 | -2,940 | +0 | -1,810 | -7,096 | +5,645 | +0 | +0 | -11,945 | +58,160 |
| sum | +147,092 | -116,650 | +2,910 | -14,811 | +13,748 | +0 | +48,795 | -29,267 | +68,410 | +0 | +1,690 | -77,041 | +44,875 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 | -15,756 | +9,160 | -818 | -19,458 | -15,165 | +0 | -6,589 | +7,533 | -1,112 | -42,205 |
| 2026-11-26 | -15,384 | -38,573 | +3,840 | +11,873 | -2,040 | +0 | +11,230 | +7,113 | +7,862 | -14,078 |
| 2026-11-27 | +9,624 | -1,489 | -3,458 | +185 | -4,312 | +0 | -4,692 | -8,031 | +8,595 | -3,579 |
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -13,728 | +16,792 | +4,898 | -3,278 | -4,965 | +0 | - | +16,982 | +16,692 | +33,393 |
| sum | -31,488 | +62,494 | +7,522 | +8,139 | -11,820 | +0 | +7,855 | +18,772 | +17,200 | +78,674 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v | -45,185 | -33,385 | -385 | -1,675 | -2,635 | -1,675 | -3,845 | -330 | +1,415 | +4,735 | -82,965 | -15,335 |
| jm | -30,690 | -25,110 | -12,600 | +4,500 | -4,500 | -2,400 | -1,830 | +4,320 | +23,250 | +0 | -45,060 | -40,230 |
| cs | +4,420 | -4,360 | +2,360 | +3,660 | -18,220 | +2,620 | +6,270 | -12,890 | -14,490 | -11,680 | -42,310 | +149,240 |
| rb | -7,970 | -5,860 | -8,750 | -9,590 | -1,330 | -7,480 | +510 | -3,520 | +6,620 | -1,990 | -39,360 | +91,720 |
| i | +12,400 | -16,100 | +19,550 | -33,400 | +1,300 | -17,200 | -4,000 | -3,100 | +1,700 | +1,200 | -37,650 | +10,600 |
| AP | -270 | +18,990 | +7,180 | -9,040 | -6,800 | +4,560 | -10,560 | -12,390 | -14,640 | -13,100 | -36,070 | -23,440 |
| pp | +7,280 | +3,860 | +1,400 | -6,500 | -20,265 | -22,650 | -5,145 | -3,655 | +4,325 | +6,590 | -34,760 | -179,300 |
| PF | -8,370 | -11,710 | -6,890 | +670 | +2,450 | -6,800 | +70 | -510 | -1,640 | +970 | -31,760 | +68,840 |
| pg | +2,800 | -11,020 | -880 | -1,020 | -11,180 | -10,080 | -1,780 | +640 | +3,480 | -900 | -29,940 | -21,760 |
| pb | +3,225 | -21,600 | -1,400 | -7,750 | -700 | -1,500 | +6,400 | -3,850 | +5,050 | -6,600 | -28,725 | +44,200 |
| CY | +5,000 | -16,175 | -1,050 | -575 | -1,150 | -3,600 | -3,675 | +2,075 | -2,525 | -4,750 | -26,425 | -17,500 |
| IF | -21,000 | -2,340 | -10,200 | -12,000 | +12,300 | -180 | -960 | +3,300 | +5,640 | -780 | -26,220 | -87,360 |
| TA | -6,810 | -4,330 | -3,620 | +1,470 | -4,360 | +1,250 | -1,050 | +2,850 | -980 | -3,240 | -18,820 | -92,290 |
| bu | -2,130 | -4,660 | +470 | +1,200 | +440 | +630 | +1,200 | -3,020 | -1,850 | -6,580 | -14,300 | -47,590 |
| sn | -29,500 | -35,700 | +16,530 | +31,010 | +1,660 | +7,200 | +9,740 | -3,970 | -8,150 | -2,900 | -14,080 | +28,020 |
| other (29) | -17,620 | -53,960 | +48,335 | +21,830 | +52,355 | +40,435 | +9,695 | -42,540 | -4,945 | +28,170 | +81,755 | +500,490 |
| m | +3,520 | +2,280 | +230 | +4,150 | -260 | +7,030 | -3,580 | -300 | +3,740 | +7,810 | +24,620 | +26,650 |
| hc | +5,300 | +20,850 | +1,250 | +12,990 | -3,820 | +7,730 | -5,840 | +7,640 | -17,260 | -4,190 | +24,650 | -34,820 |
| MA | +3,770 | +6,260 | -10 | +1,890 | +13,300 | +6,220 | +3,090 | -3,660 | -3,900 | +0 | +26,960 | +27,440 |
| SR | +13,930 | +19,140 | +12,290 | +5,920 | -5,590 | -9,680 | +1,750 | -3,440 | -7,800 | +670 | +27,190 | +129,720 |
| sp | -16,160 | +1,140 | -3,320 | -1,060 | +420 | -6,820 | +16,400 | +11,460 | +340 | +29,100 | +31,500 | +65,880 |
| SF | -2,940 | -2,390 | -8,460 | +5,790 | +2,960 | -790 | +4,640 | +19,430 | +13,380 | +7,190 | +38,810 | +63,120 |
| a | +490 | +8,070 | +2,820 | +5,260 | +1,800 | +4,080 | +7,590 | +2,130 | +8,080 | +460 | +40,780 | +7,820 |
| l | +4,420 | +22,775 | +7,095 | +20,005 | +25,105 | +10,910 | +12,540 | -16,280 | -21,140 | +6,175 | +71,605 | +136,970 |
| j | +23,400 | +24,000 | +15,950 | +4,900 | +4,000 | +5,250 | +7,000 | +16,750 | -15,600 | +5,050 | +90,700 | +112,400 |
| cu | +15,200 | -9,350 | +13,250 | +15,000 | +1,300 | +9,850 | +6,000 | +13,000 | +13,750 | +16,750 | +94,750 | +161,200 |
| all products | -83,490 | -130,685 | +91,145 | +57,635 | +38,580 | +16,910 | +50,630 | -29,860 | -24,150 | +58,160 | +44,875 | +1,064,685 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | cs | +0 | -2,660 | -260 | +3,100 | -9,360 | +2,160 | +9,660 | -12,020 | -20,580 | -23,040 | -53,000 |
| china_pairs | rb | -16,800 | -12,960 | -7,200 | +1,440 | +1,440 | -7,200 | +0 | -4,500 | +720 | -735 | -45,795 |
| trading | IF | -16,920 | -390 | -15,330 | -18,540 | +4,380 | -375 | +240 | +165 | +4,320 | -2,970 | -45,420 |
| fpe | jm | -29,574 | -23,850 | -12,600 | +4,410 | -4,365 | -2,280 | -2,280 | +4,512 | +23,085 | +0 | -42,942 |
| ks_branch | al | -7,080 | -14,640 | -10,140 | +660 | +3,640 | +2,380 | -11,740 | -9,620 | +4,560 | +1,360 | -40,620 |
| fpe | AP | -255 | +17,935 | +6,715 | -9,379 | -6,460 | +4,560 | -10,080 | -11,963 | -15,062 | -12,445 | -36,434 |
| fund_v3 | PF | -7,560 | -11,160 | -9,720 | +1,600 | +1,600 | -4,200 | -460 | +0 | -940 | -1,400 | -32,240 |
| fund_v3 | i | +4,600 | -9,500 | +11,700 | -16,400 | +400 | -10,900 | -2,600 | -1,700 | +1,100 | -3,600 | -26,900 |
| fund_v3 | v | -20,580 | -9,220 | +70 | -420 | -1,280 | -3,120 | -790 | +880 | +2,670 | +5,800 | -25,990 |
| fund_v3 | CY | +2,800 | -13,500 | +600 | -400 | -1,400 | -450 | -6,500 | +2,300 | -4,100 | -3,300 | -23,950 |
| stat_arb | eg | -6,120 | -9,950 | -9,540 | +770 | -3,720 | +3,080 | -4,960 | +1,680 | +1,920 | +4,290 | -22,550 |
| fund_v3 | TA | -8,360 | -10,180 | -4,460 | +5,120 | -520 | -7,640 | -1,900 | +2,160 | +2,160 | +1,080 | -22,540 |
| chem_fund | v | -11,392 | -6,465 | -150 | -720 | -1,762 | -405 | -240 | +0 | -285 | -75 | -21,495 |
| stat_arb | v | -10,780 | -10,900 | -80 | +0 | +165 | +960 | -195 | -550 | +1,500 | +1,000 | -18,880 |
| fund_v3 | pg | +960 | -5,600 | -1,600 | +1,080 | -6,880 | -7,040 | -840 | +1,400 | +0 | +0 | -18,520 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -91,155 | -59,300 | -233,335 | -148,495 | -3.36 | -64,645 | 26 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,141 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +10,800 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +52,021 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| stat_arb | 6 | 20261127091051_9f7e9a742805.csv | data | 9f7e9a7 | 216 | +31,548 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| agri_event | 24 | 20261208090656_8f0b7b90cc1f.csv | data | 8f0b7b9 | 5 | +0 |
| fund_v3 | 13 | 20261208090656_9bfee9a54b60.csv | code | 9bfee9a | 3 | +79 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-08): 100% of held notional benchmarked (1 contract(s) unbenchmarked); 15 contract(s) (19%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 66 forward day(s), 8 legacy day(s)
merge weights (2026-12-08): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 74 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 66 day(s), max 22,683 CNY, 2 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 13 day(s), max 7,250 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-08 05:57 UTC
