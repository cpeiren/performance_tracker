# Performance tracker - 2026-12-11   (reconciled through 2026-12-11)

## ALERTS
- VINTAGE agri_event: 7 historical row(s) restated (net -4,650 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261211091213_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-11: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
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
- BACKTEST REVISED: agri_event -- 7 mature row(s) changed since last run (net -4650 CNY, largest 2026-02-24 +50705 -> +47280; first 2026-02-09, last 2026-02-25). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-11: 6 unbenchmarked leg(s), +28 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-11, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +28,365 | expected (1 x bt +72,804) = +72,804 | gap -44,439
  exec_cost +3,228 (slip +3,200, unbench +28) | marking -36,640 | bookdiff +0 (carry +0, new +0) | intraday +0 | offbook +0 (0 contract(s)) | residual -7 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -4,565 is held out of resid
  fees +2,024 | broker residual +0 -> live net +26,341

## Cumulative bridge (live since 2026-08-18, 77 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,219,732 | -107,525 | +7,395 | +103,847 | +2,047 | +1,450 | -4,565 | -27,926 | +1,194,455 | -87,501 | +15,404 | +1,122,358 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 77 | +1,122,358 | 4.01 | -330,281 | 61% |
| live net last-20d | 20 | +530,444 | 7.34 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 77 | +1,122,358 | 4.01 | -330,281 | 61% |
| bt scaled live-to-date | 77 | +1,219,732 | 4.00 | -381,526 | 68% |
| bt scaled last-20d | 20 | +576,823 | 7.70 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 77 | +1,219,732 | 4.00 | -381,526 | 68% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| live window (77d) | 34152 | 1984.7 | +87,745 | -10,775 | +98,520 | +0.48 | 373 | +19,780 |
exec-only bps over the window: +0.53; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 53 | 215 | 178.2 | -45,030 | +5,520 | -39,510 | -2.22 |
| IF | 36 | 108 | 135.4 | -34,740 | +3,720 | -31,020 | -2.29 |
| rb | 65 | 2753 | 84.1 | +25,970 | +3,900 | +29,870 | +3.55 |
| pg | 37 | 71 | 9.2 | +22,780 | +390 | +23,170 | +25.27 |
| hc | 68 | 2965 | 95.8 | -30,260 | +7,480 | -22,780 | -2.38 |
| y | 66 | 479 | 41.7 | +18,570 | +2,840 | +21,410 | +5.13 |
| CY | 59 | 437 | 47.4 | +12,300 | +9,000 | +21,300 | +4.50 |
| al | 61 | 926 | 104.5 | +16,412 | +3,850 | +20,262 | +1.94 |
| zn | 57 | 567 | 72.6 | -17,788 | +1,000 | -16,788 | -2.31 |
| SF | 70 | 1225 | 36.2 | +10,405 | +1,115 | +11,520 | +3.19 |
| pb | 64 | 1384 | 109.9 | +2,750 | +7,725 | +10,475 | +0.95 |
| SA | 72 | 1420 | 28.3 | +5,770 | +4,650 | +10,420 | +3.68 |
| bu | 68 | 761 | 35.1 | -12,145 | +1,795 | -10,350 | -2.95 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| pp | 71 | 528 | 23.3 | +8,680 | +850 | +9,530 | +4.09 |
| other (39) | - | 20171 | 908.1 | -4,000 | +63,715 | +59,715 | +0.66 |
| all products | - | 34152 | 1984.7 | -10,775 | +118,300 | +107,525 | +0.54 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,540,965 | +407,720 | +402,199 | forward w=0.8 |
| Fundamental factor | yes | +965,013 | +663,089 | +665,395 | forward w=2 |
| Cross-product pairs | yes | +85,910 | +42,766 | +6,356 | forward w=1.5 |
| Calendar extended pool | yes | +682,580 | +61,411 | +118,311 | forward w=0.25 |
| Chemical fundamental | yes | +524,760 | +66,220 | -7,197 | forward w=1.5 |
| Agriculture event-driven | no | -4,435 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +380,859 | +45,773 | +81,388 | forward w=1 |
| Fund pipeline ensemble | yes | +2,101,990 | -6,096 | +23,700 | forward w=0.1 |
| Outright trend + basis | yes | +615,615 | +50,092 | +51,018 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -2,232 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +7,016 | +21,650 | -17,565 | -858 | -1,185 | +0 | -4,565 | +5,079 | -15,558 | +0 | +0 | +34,350 | +28,365 |
| sum | +203,484 | -6,520 | -1,898 | +12,715 | +17,918 | +0 | +47,705 | +2,881 | +19,282 | +0 | +1,500 | +607 | +297,675 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +156 | -32,582 | -3,652 | -8,746 | -17,040 | +0 | - | -2,539 | -9,820 | -74,224 |
| sum | -9,496 | +61,958 | -4,972 | +11,475 | +3,742 | +0 | +10,712 | +11,129 | -14,000 | +70,549 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rb | -9,590 | -1,330 | -7,480 | +510 | -3,520 | +6,620 | -2,000 | +4,320 | -8,890 | -48,850 | -70,210 | +38,290 |
| AP | -9,040 | -6,800 | +4,560 | -10,560 | -12,390 | -14,640 | -13,000 | -3,800 | -2,520 | +990 | -67,200 | -28,670 |
| i | -33,400 | +1,300 | -17,200 | -4,000 | -3,100 | +1,700 | +1,100 | +0 | +100 | -950 | -54,450 | +9,650 |
| pp | -6,500 | -20,265 | -22,650 | -5,145 | -3,655 | +4,325 | +1,725 | +9,585 | +1,580 | -4,490 | -45,490 | -177,490 |
| pb | -7,750 | -700 | -1,500 | +6,400 | -3,850 | +5,050 | -8,300 | -975 | -19,825 | +4,950 | -26,500 | +26,650 |
| pg | -1,020 | -11,180 | -10,080 | -1,780 | +640 | +3,480 | -1,440 | -2,120 | +780 | +1,600 | -21,120 | -22,040 |
| SR | +5,920 | -5,590 | -9,680 | +1,750 | -3,440 | -7,800 | -3,960 | +4,980 | +1,940 | -4,720 | -20,600 | +127,290 |
| cs | +3,660 | -18,220 | +2,620 | +6,270 | -12,890 | -14,490 | -6,500 | -13,910 | +22,040 | +13,430 | -17,990 | +175,980 |
| ss | +1,800 | +1,225 | +10,700 | -4,900 | -2,050 | -8,450 | -6,775 | -1,825 | +3,725 | -6,250 | -12,800 | -1,275 |
| br | -650 | -1,700 | -3,550 | +1,000 | +2,250 | -750 | -4,000 | -700 | +100 | -3,550 | -11,550 | -29,975 |
| y | +2,800 | +540 | -6,520 | -6,150 | -3,970 | +320 | -3,160 | -3,570 | +8,180 | +300 | -11,230 | -148,470 |
| bu | +1,200 | +440 | +630 | +1,200 | -3,020 | -1,850 | -6,540 | +2,420 | +950 | -5,640 | -10,210 | -49,820 |
| IH | -300 | -2,400 | -3,000 | +420 | +1,020 | -2,160 | -600 | +3,540 | +6,240 | -12,720 | -9,960 | +96,420 |
| PF | +670 | +2,450 | -6,800 | +70 | -510 | -1,640 | +1,770 | +1,140 | +1,510 | -6,390 | -7,730 | +65,900 |
| lh | -2,480 | +2,000 | +3,440 | +400 | -960 | -2,080 | -3,200 | -1,680 | -1,120 | +1,760 | -3,920 | +19,040 |
| other (29) | +42,590 | +29,715 | +39,590 | +17,185 | +10,540 | -3,240 | +26,315 | +30,900 | +32,780 | +27,495 | +253,870 | +238,070 |
| p | -1,640 | -1,320 | +9,200 | +3,220 | +9,320 | -2,560 | -7,710 | -640 | +11,890 | +8,510 | +28,270 | +32,330 |
| zn | +1,700 | +12,875 | +375 | +2,425 | +975 | -325 | +350 | -150 | -6,475 | +17,950 | +29,700 | +75,000 |
| sn | +31,010 | +1,660 | +7,200 | +9,740 | -3,970 | -8,150 | -3,220 | -640 | -400 | -2,210 | +31,020 | +24,450 |
| IF | -12,000 | +12,300 | -180 | -960 | +3,300 | +5,640 | +2,820 | +2,460 | +1,380 | +19,020 | +33,780 | -60,900 |
| l | +20,005 | +25,105 | +10,910 | +12,540 | -16,280 | -21,140 | +7,105 | -30 | +11,735 | -7,930 | +42,020 | +141,675 |
| sp | -1,060 | +420 | -6,820 | +16,400 | +11,460 | +340 | +22,380 | +8,500 | +11,800 | -20,700 | +42,720 | +58,760 |
| OI | +3,820 | +7,970 | +18,960 | +4,580 | -25,840 | +1,220 | -1,760 | +25,370 | -6,350 | +16,310 | +44,280 | +26,220 |
| SF | +5,790 | +2,960 | -790 | +4,640 | +19,430 | +13,380 | +7,020 | -390 | +2,160 | -1,650 | +52,550 | +63,070 |
| al | +7,100 | +5,825 | -4,875 | -10,625 | -2,350 | +9,300 | +27,000 | -6,225 | +9,275 | +23,100 | +57,525 | +335,850 |
| cu | +15,000 | +1,300 | +9,850 | +6,000 | +13,000 | +13,750 | +22,250 | -12,250 | -15,000 | +19,000 | +72,900 | +158,450 |
| all products | +57,635 | +38,580 | +16,910 | +50,630 | -29,860 | -24,150 | +47,670 | +44,310 | +67,585 | +28,365 | +297,675 | +1,194,455 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fpe | AP | -9,379 | -6,460 | +4,560 | -10,080 | -11,963 | -15,062 | -12,350 | -3,395 | -2,604 | +1,034 | -65,699 |
| china_pairs | rb | +1,440 | +1,440 | -7,200 | +0 | -4,500 | +720 | -1,155 | -210 | -7,740 | -37,515 | -54,720 |
| fund_v3 | cs | +3,100 | -9,360 | +2,160 | +9,660 | -12,020 | -20,580 | -15,740 | -18,280 | +17,280 | +1,740 | -42,040 |
| ks_branch | al | +660 | +3,640 | +2,380 | -11,740 | -9,620 | +4,560 | +1,460 | -1,760 | -10,100 | -17,120 | -37,640 |
| fund_v3 | i | -16,400 | +400 | -10,900 | -2,600 | -1,700 | +1,100 | -4,400 | +2,700 | +200 | -4,600 | -36,200 |
| fund_v3 | SR | +6,320 | -4,760 | -5,240 | +1,960 | +1,040 | -16,740 | -6,240 | -460 | +4,540 | -7,160 | -26,740 |
| chem_fund | pp | -4,500 | -9,488 | -10,102 | -3,885 | -1,455 | +1,680 | +1,485 | +3,368 | +2,452 | -900 | -21,345 |
| china_pairs | pp | -2,190 | -10,350 | -10,920 | -5,280 | +1,522 | +8,572 | -2,160 | +4,792 | -4,620 | +638 | -19,995 |
| ks_branch | hc | -1,760 | -1,696 | +984 | -2,536 | +1,008 | -3,456 | -5,312 | -24 | -1,680 | -4,104 | -18,576 |
| fund_v3 | y | +1,360 | +480 | -5,900 | -3,920 | -5,820 | -580 | -3,720 | +60 | +0 | +360 | -17,680 |
| fpe | i | -10,540 | +0 | -1,950 | -695 | -675 | +0 | +0 | +0 | +20 | -480 | -14,320 |
| fund_v3 | pb | +400 | +1,450 | -2,500 | +5,750 | -3,950 | +7,300 | -5,950 | -1,600 | -18,450 | +4,550 | -13,000 |
| stat_arb | br | -900 | -1,650 | -3,050 | +0 | +0 | -1,300 | +0 | -1,350 | -1,600 | -2,800 | -12,650 |
| fund_v3 | pg | +1,080 | -6,880 | -7,040 | -840 | +1,400 | +0 | +0 | +0 | +0 | +0 | -12,280 |
| fund_v3 | lh | +0 | +0 | +0 | +160 | -3,520 | -4,320 | -4,000 | -2,400 | -1,920 | +3,840 | -12,160 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -46,775 | -44,590 | -190,030 | -149,470 | -2.36 | -29,285 | 29 | 100% |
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
| agri_event | +9,725 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,827 |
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
| agri_event | 27 | 20261211091213_8f0b7b90cc1f.csv | data | 8f0b7b9 | 7 | -4,650 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-11): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 13 contract(s) (19%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 69 forward day(s), 8 legacy day(s)
merge weights (2026-12-11): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 77 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 69 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 29 day(s), max 9,930 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-11 05:57 UTC
