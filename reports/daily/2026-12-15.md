# Performance tracker - 2026-12-15   (reconciled through 2026-12-15)

## ALERTS
- VINTAGE agri_event: 12 historical row(s) restated (net +600 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261215090733_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 2 historical row(s) restated (net -10 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261215090733_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-15: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-10); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- BACKTEST REVISED: agri_event -- 8 mature row(s) changed since last run (net +400 CNY, largest 2026-03-06 +27930 -> +29955; first 2026-02-06, last 2026-03-06). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-15: 18 unbenchmarked leg(s), +415 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-15, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -7,850 | expected (1.6 x bt +118,452) = +189,523 | gap -197,373
  exec_cost +2,995 (slip +2,580, unbench +415) | marking -109,660 | bookdiff +2,939 (carry -200, new +3,139) | intraday +380 | offbook +0 (0 contract(s)) | residual -110,782 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +22,745 is held out of resid
  fees +4,819 | broker residual +0 -> live net -12,669

## Cumulative bridge (live since 2026-08-18, 79 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,379,551 | -128,415 | -28,805 | +107,926 | +2,927 | +1,450 | +22,745 | -130,515 | +1,226,865 | -94,498 | +15,413 | +1,147,780 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 79 | +1,147,780 | 4.04 | -330,281 | 61% |
| live net last-20d | 20 | +430,225 | 6.17 | -212,549 | 70% | (small sample)
| live net 2026-YTD | 79 | +1,147,780 | 4.04 | -330,281 | 61% |
| bt scaled live-to-date | 79 | +1,379,551 | 4.24 | -381,526 | 67% |
| bt scaled last-20d | 20 | +578,007 | 6.57 | -144,056 | 65% | (small sample)
| bt scaled 2026-YTD | 79 | +1,379,551 | 4.24 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| live window (79d) | 36979 | 2150.4 | +106,265 | -3,808 | +110,072 | +0.53 | 396 | +22,150 |
exec-only bps over the window: +0.55; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 55 | 236 | 195.2 | -47,670 | +5,820 | -41,850 | -2.14 |
| IF | 38 | 128 | 158.7 | -32,550 | +4,290 | -28,260 | -1.78 |
| rb | 67 | 3018 | 91.9 | +23,465 | +4,765 | +28,230 | +3.07 |
| y | 68 | 518 | 44.9 | +20,805 | +2,855 | +23,660 | +5.27 |
| hc | 70 | 3162 | 101.9 | -29,855 | +7,045 | -22,810 | -2.24 |
| pg | 38 | 75 | 9.6 | +20,700 | +490 | +21,190 | +22.15 |
| CY | 61 | 461 | 49.9 | +11,675 | +9,400 | +21,075 | +4.23 |
| zn | 59 | 615 | 78.1 | -19,938 | +1,125 | -18,812 | -2.41 |
| al | 63 | 976 | 109.2 | +13,038 | +5,075 | +18,112 | +1.66 |
| pb | 66 | 1486 | 117.7 | +1,800 | +11,000 | +12,800 | +1.09 |
| SF | 71 | 1334 | 39.3 | +10,675 | +805 | +11,480 | +2.92 |
| FG | 78 | 1736 | 31.0 | +4,340 | +7,060 | +11,400 | +3.68 |
| SA | 74 | 1498 | 29.8 | +5,190 | +5,390 | +10,580 | +3.55 |
| cs | 76 | 1872 | 46.3 | +4,135 | +5,150 | +9,285 | +2.01 |
| ru | 57 | 216 | 41.8 | +7,950 | +1,175 | +9,125 | +2.18 |
| other (40) | - | 19648 | 1005.1 | +2,432 | +60,778 | +63,210 | +0.63 |
| all products | - | 36979 | 2150.4 | -3,808 | +132,222 | +128,415 | +0.60 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,597,815 | +465,526 | +419,167 | forward w=0.8 |
| Fundamental factor | yes | +1,029,001 | +866,580 | +760,255 | forward w=2 |
| Cross-product pairs | yes | +71,565 | +19,912 | -4,580 | forward w=1.5 |
| Calendar extended pool | yes | +634,475 | +47,983 | +105,135 | forward w=0.25 |
| Chemical fundamental | yes | +513,465 | +37,096 | -30,664 | forward w=1.5 |
| Agriculture event-driven | no | +27,760 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +376,168 | +41,082 | +106,764 | forward w=1 |
| Fund pipeline ensemble | yes | +2,062,739 | -11,593 | +5,282 | forward w=0.1 |
| Outright trend + basis | yes | +564,360 | +24,207 | +44,985 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -34,996 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -11,700 | +42,460 | +1,485 | -7,045 | -29,955 | +0 | +22,745 | -27,498 | +2,325 | +0 | +0 | -667 | -7,850 |
| sum | +191,124 | +72,640 | -40,905 | +2,760 | -1,342 | +0 | +45,620 | -8,549 | -1,592 | +0 | +1,500 | -27,386 | +233,870 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -44,570 | -158,855 | +5,049 | -3,309 | +2,529 | +0 | - | -23,307 | +3,013 | -219,450 |
| sum | -65,098 | -93,913 | +3,699 | -1,064 | +2,266 | +0 | +6,669 | +776 | +10,426 | -136,240 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rb | -7,480 | +510 | -3,520 | +6,620 | -2,000 | +4,320 | -8,890 | -27,750 | -45,780 | +13,090 | -70,880 | +26,700 |
| AP | +4,560 | -10,560 | -12,390 | -14,640 | -13,000 | -3,800 | -2,520 | +540 | +9,360 | -17,380 | -59,830 | -37,140 |
| IH | -3,000 | +420 | +1,020 | -2,160 | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -13,620 | -28,020 | +75,660 |
| bu | +630 | +1,200 | -3,020 | -1,850 | -6,540 | +2,420 | +950 | -440 | -10,690 | -8,710 | -26,050 | -64,020 |
| pp | -22,650 | -5,145 | -3,655 | +4,325 | +1,725 | +9,585 | +1,580 | -2,305 | -5,220 | -650 | -22,410 | -181,175 |
| ss | +10,700 | -4,900 | -2,050 | -8,450 | -6,775 | -1,825 | +3,725 | +225 | -5,725 | -6,675 | -21,750 | -7,200 |
| SR | -9,680 | +1,750 | -3,440 | -7,800 | -3,960 | +4,980 | +1,940 | -940 | +7,600 | -11,850 | -21,400 | +126,820 |
| i | -17,200 | -4,000 | -3,100 | +1,700 | +1,100 | +0 | +100 | -450 | +2,050 | +1,050 | -18,750 | +13,250 |
| CY | -3,600 | -3,675 | +2,075 | -2,525 | -1,550 | +20,150 | -6,000 | -14,075 | +1,225 | -9,200 | -17,175 | -22,200 |
| pg | -10,080 | -1,780 | +640 | +3,480 | -1,440 | -2,120 | +780 | -480 | +4,460 | -7,720 | -14,260 | -27,380 |
| PF | -6,800 | +70 | -510 | -1,640 | +1,770 | +1,140 | +1,510 | -950 | -9,220 | +520 | -14,110 | +62,640 |
| y | -6,520 | -6,150 | -3,970 | +320 | -3,160 | -3,570 | +8,180 | -1,410 | +2,450 | +550 | -13,280 | -147,180 |
| eb | +2,355 | +8,095 | -10,460 | +1,185 | -3,130 | +7,580 | -325 | +1,875 | -20,610 | +1,455 | -11,980 | -7,655 |
| l | +10,910 | +12,540 | -16,280 | -21,140 | +7,105 | -30 | +11,735 | +10,810 | -39,225 | +11,780 | -11,795 | +132,970 |
| br | -3,550 | +1,000 | +2,250 | -750 | -4,000 | -700 | +100 | -600 | -5,250 | +850 | -10,650 | -31,425 |
| other (30) | +56,395 | +50,705 | -5,325 | -51,000 | -10,705 | -21,075 | +35,820 | +27,185 | +70,330 | +13,665 | +165,995 | +478,880 |
| IF | -180 | -960 | +3,300 | +5,640 | +2,820 | +2,460 | +1,380 | +18,120 | +1,080 | -12,540 | +21,120 | -73,260 |
| jm | -2,400 | -1,830 | +4,320 | +23,250 | +0 | +0 | +0 | +0 | +0 | +0 | +23,340 | -40,230 |
| zn | +375 | +2,425 | +975 | -325 | +350 | -150 | -6,475 | +12,000 | +17,725 | -2,275 | +24,625 | +84,500 |
| FG | -1,400 | -13,300 | -1,740 | +6,180 | +20,480 | +7,040 | +3,980 | +1,820 | +6,140 | -1,040 | +28,160 | +108,740 |
| OI | +18,960 | +4,580 | -25,840 | +1,220 | -1,760 | +25,370 | -6,350 | +14,790 | +2,680 | +4,880 | +38,530 | +32,260 |
| p | +9,200 | +3,220 | +9,320 | -2,560 | -7,710 | -640 | +11,890 | +9,950 | +5,480 | +2,000 | +40,150 | +41,250 |
| SF | -790 | +4,640 | +19,430 | +13,380 | +7,020 | -390 | +2,160 | -1,650 | +1,480 | +6,140 | +51,420 | +70,690 |
| sp | -6,820 | +16,400 | +11,460 | +340 | +22,380 | +8,500 | +11,800 | -29,980 | +11,660 | +9,180 | +54,920 | +70,320 |
| al | -4,875 | -10,625 | -2,350 | +9,300 | +27,000 | -6,225 | +9,275 | +21,350 | +20,850 | +2,450 | +66,150 | +357,400 |
| cu | +9,850 | +6,000 | +13,000 | +13,750 | +22,250 | -12,250 | -15,000 | +19,750 | +8,250 | +16,200 | +81,800 | +183,650 |
| all products | +16,910 | +50,630 | -29,860 | -24,150 | +47,670 | +44,310 | +67,585 | +46,285 | +22,340 | -7,850 | +233,870 | +1,226,865 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | -7,200 | +0 | -4,500 | +720 | -1,155 | -210 | -7,740 | -25,620 | -49,440 | -870 | -96,015 |
| fpe | AP | +4,560 | -10,080 | -11,963 | -15,062 | -12,350 | -3,395 | -2,604 | +564 | +9,776 | -14,601 | -55,155 |
| ks_branch | al | +2,380 | -11,740 | -9,620 | +4,560 | +1,460 | -1,760 | -10,100 | -10,260 | -8,220 | +4,980 | -38,320 |
| fund_v3 | CY | -450 | -6,500 | +2,300 | -4,100 | -4,100 | +13,500 | -4,550 | -11,250 | +600 | -12,300 | -26,850 |
| fund_v3 | y | -5,900 | -3,920 | -5,820 | -580 | -3,720 | +60 | +0 | -980 | +900 | -2,460 | -22,420 |
| fund_v3 | i | -10,900 | -2,600 | -1,700 | +1,100 | -4,400 | +2,700 | +200 | -3,200 | -2,200 | +0 | -21,000 |
| stat_arb | bu | +1,960 | -1,870 | -2,340 | -1,290 | -5,000 | +2,100 | +400 | -1,140 | -7,320 | -5,350 | -19,850 |
| fund_v3 | cs | +2,160 | +9,660 | -12,020 | -20,580 | -15,740 | -18,280 | +17,280 | +2,960 | +13,400 | +3,660 | -17,500 |
| ks_branch | hc | +984 | -2,536 | +1,008 | -3,456 | -5,312 | -24 | -1,680 | -3,984 | +2,056 | -4,544 | -17,488 |
| fund_v3 | SR | -5,240 | +1,960 | +1,040 | -16,740 | -6,240 | -460 | +4,540 | -1,560 | +17,700 | -11,600 | -16,600 |
| fund_v3 | SA | +5,360 | -960 | -6,720 | -1,800 | -3,680 | +480 | -2,560 | -1,760 | -3,840 | +400 | -15,080 |
| ks_ext | IH | -3,150 | +1,575 | -1,395 | -405 | -45 | +3,120 | +4,335 | -3,120 | -8,190 | -6,930 | -14,205 |
| chem_fund | pp | -10,102 | -3,885 | -1,455 | +1,680 | +1,485 | +3,368 | +2,452 | -300 | +6,105 | -12,728 | -13,380 |
| fund_v3 | lh | +0 | +160 | -3,520 | -4,320 | -4,000 | -2,400 | -1,920 | +3,840 | +0 | +0 | -12,160 |
| fpe | ni | +0 | -3,515 | -2,185 | -2,261 | -3,000 | -1,440 | +1,440 | +560 | -1,397 | +0 | -11,798 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -20,380 | +23,700 | -163,610 | -149,445 | -1.51 | +11,395 | 31 | 100% |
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
| agri_event | +9,750 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,830 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| stat_arb | 7 | 20261210091234_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -70 |
| agri_event | 29 | 20261215090733_8f0b7b90cc1f.csv | data | 8f0b7b9 | 12 | +600 |
| fund_v3 | 16 | 20261215090733_9bfee9a54b60.csv | data | 9bfee9a | 2 | -10 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-15): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 17 contract(s) (21%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 71 forward day(s), 8 legacy day(s)
merge weights (2026-12-15): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 79 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 70 day(s), max 22,683 CNY, 1 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 29 day(s), max 10,280 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-15 05:58 UTC
