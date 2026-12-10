# Performance tracker - 2026-12-10   (reconciled through 2026-12-10)

## ALERTS
- VINTAGE agri_event: 33 historical row(s) restated (net +2,875 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261210091234_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 2 historical row(s) restated (net +12 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261210091234_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- VINTAGE stat_arb: 1 historical row(s) restated (net -70 CNY, cause data, commit 9f7e9a7) -- kept as vintages/stat_arb/20261210091234_9f7e9a742805.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-10: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-07); the bridge keeps the pins.
- BT REVISED vs PINS: agri_event current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 9930 CNY, first 2026-12-07); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- BACKTEST REVISED: agri_event -- 12 mature row(s) changed since last run (net +4525 CNY, largest 2026-02-24 +47280 -> +50705; first 2026-01-06, last 2026-05-07). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-10: 7 unbenchmarked leg(s), +382 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-10, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +65,860 | expected (1 x bt +64,139) = +64,139 | gap +1,721
  exec_cost -1,198 (slip -1,580, unbench +382) | marking -13,855 | bookdiff +0 (carry +0, new +0) | intraday +0 | offbook +0 (0 contract(s)) | residual +1,819 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +12,560 is held out of resid
  fees +1,645 | broker residual +0 -> live net +64,215

## Cumulative bridge (live since 2026-08-18, 76 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,142,331 | -104,298 | +42,010 | +103,847 | +2,047 | +1,450 | +12,560 | -35,582 | +1,164,365 | -85,477 | +15,391 | +1,094,279 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 76 | +1,094,279 | 3.94 | -330,281 | 61% |
| live net last-20d | 20 | +591,238 | 7.96 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 76 | +1,094,279 | 3.94 | -330,281 | 61% |
| bt scaled live-to-date | 76 | +1,142,331 | 3.80 | -381,526 | 67% |
| bt scaled last-20d | 20 | +641,890 | 7.97 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 76 | +1,142,331 | 3.80 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| live window (76d) | 33331 | 1942.5 | +84,545 | -12,712 | +97,258 | +0.47 | 367 | +19,752 |
exec-only bps over the window: +0.54; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 52 | 211 | 174.9 | -44,670 | +5,340 | -39,330 | -2.25 |
| IF | 35 | 107 | 134.3 | -36,420 | +3,600 | -32,820 | -2.44 |
| rb | 64 | 2681 | 81.9 | +23,180 | +4,250 | +27,430 | +3.35 |
| pg | 37 | 71 | 9.2 | +22,780 | +390 | +23,170 | +25.27 |
| CY | 58 | 436 | 47.3 | +12,150 | +8,975 | +21,125 | +4.47 |
| al | 61 | 926 | 104.5 | +16,412 | +3,850 | +20,262 | +1.94 |
| hc | 67 | 2885 | 93.3 | -26,875 | +7,685 | -19,190 | -2.06 |
| zn | 56 | 555 | 71.2 | -17,338 | +1,125 | -16,212 | -2.28 |
| y | 65 | 467 | 40.7 | +12,270 | +2,900 | +15,170 | +3.73 |
| SF | 69 | 1223 | 36.1 | +10,375 | +1,105 | +11,480 | +3.18 |
| SA | 71 | 1407 | 28.0 | +6,100 | +4,540 | +10,640 | +3.80 |
| pb | 63 | 1373 | 109.0 | +2,712 | +7,788 | +10,500 | +0.96 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| bu | 67 | 750 | 34.7 | -11,850 | +1,800 | -10,050 | -2.90 |
| cs | 73 | 1509 | 37.5 | +4,290 | +5,175 | +9,465 | +2.53 |
| other (39) | - | 18588 | 864.9 | +4,620 | +57,738 | +62,358 | +0.72 |
| all products | - | 33331 | 1942.5 | -12,712 | +117,010 | +104,298 | +0.54 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,532,390 | +400,860 | +380,455 | forward w=0.8 |
| Fundamental factor | yes | +937,897 | +608,857 | +649,655 | forward w=2 |
| Cross-product pairs | yes | +95,185 | +56,678 | +14,958 | forward w=1.5 |
| Calendar extended pool | yes | +651,025 | +53,522 | +114,634 | forward w=0.25 |
| Chemical fundamental | yes | +514,190 | +50,366 | +4,233 | forward w=1.5 |
| Agriculture event-driven | no | -32,485 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +376,261 | +41,176 | +90,334 | forward w=1 |
| Fund pipeline ensemble | yes | +2,025,805 | -13,715 | +24,132 | forward w=0.1 |
| Outright trend + basis | yes | +627,090 | +55,830 | +66,892 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -36,445 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | +17,776 | +8,300 | -5,618 | +18,912 | +10,568 | +0 | +13,695 | +29,446 | +23,818 | +0 | +0 | -25,753 | +91,145 |
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +528 | +32,000 | -18,968 | +3,184 | +25,238 | +0 | +12,560 | +16,762 | +277 | +0 | +0 | -5,722 | +65,860 |
| sum | +199,516 | -13,960 | +1,088 | +27,950 | +39,915 | +0 | +70,345 | +32,760 | +58,975 | +0 | +1,500 | -59,359 | +358,730 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | +9,624 | -1,489 | -3,458 | +185 | -4,312 | +0 | -4,692 | -8,031 | +8,595 | -3,579 |
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -21,584 | +18,322 | -14,872 | -7,860 | +14,985 | +0 | - | +4,527 | +1,365 | -5,117 |
| sum | -14,756 | +98,961 | -13,740 | +15,871 | +26,715 | +0 | +2,438 | +11,148 | +4,733 | +131,370 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AP | +7,180 | -9,040 | -6,800 | +4,560 | -10,560 | -12,390 | -14,640 | -13,000 | -3,800 | -2,610 | -61,100 | -29,750 |
| rb | -8,750 | -9,590 | -1,330 | -7,480 | +510 | -3,520 | +6,620 | -2,000 | +4,320 | -22,780 | -44,000 | +73,250 |
| pp | +1,400 | -6,500 | -20,265 | -22,650 | -5,145 | -3,655 | +4,325 | +1,725 | +9,585 | -125 | -41,305 | -174,705 |
| i | +19,550 | -33,400 | +1,300 | -17,200 | -4,000 | -3,100 | +1,700 | +1,100 | +0 | -150 | -34,200 | +10,350 |
| pb | -1,400 | -7,750 | -700 | -1,500 | +6,400 | -3,850 | +5,050 | -8,300 | -975 | -15,025 | -28,050 | +26,500 |
| pg | -880 | -1,020 | -11,180 | -10,080 | -1,780 | +640 | +3,480 | -1,440 | -2,120 | -140 | -24,520 | -24,560 |
| cs | +2,360 | +3,660 | -18,220 | +2,620 | +6,270 | -12,890 | -14,490 | -6,500 | -13,910 | +27,600 | -23,500 | +168,110 |
| ni | -19,040 | +2,700 | +420 | -16,810 | +10,050 | +6,870 | +4,970 | +3,350 | +1,150 | -5,750 | -12,090 | +3,810 |
| br | -50 | -650 | -1,700 | -3,550 | +1,000 | +2,250 | -750 | -4,000 | -700 | -300 | -8,450 | -26,825 |
| PF | -6,890 | +670 | +2,450 | -6,800 | +70 | -510 | -1,640 | +1,770 | +1,140 | +1,470 | -8,270 | +72,250 |
| TA | -3,620 | +1,470 | -4,360 | +1,250 | -1,050 | +2,850 | -980 | -3,070 | -150 | +40 | -7,620 | -92,230 |
| al | -37,950 | +7,100 | +5,825 | -4,875 | -10,625 | -2,350 | +9,300 | +27,000 | -6,225 | +6,125 | -6,675 | +309,600 |
| SR | +12,290 | +5,920 | -5,590 | -9,680 | +1,750 | -3,440 | -7,800 | -3,960 | +4,980 | -90 | -5,620 | +129,980 |
| CY | -1,050 | -575 | -1,150 | -3,600 | -3,675 | +2,075 | -2,525 | -1,550 | +20,150 | -12,200 | -4,100 | -6,350 |
| hc | +1,250 | +12,990 | -3,820 | +7,730 | -5,840 | +7,640 | -17,260 | -5,830 | -1,510 | +700 | -3,950 | -37,270 |
| other (29) | -1,275 | +1,075 | +45,870 | +48,930 | -80 | -23,835 | +5,195 | -850 | +8,815 | +93,555 | +177,400 | +91,480 |
| m | +230 | +4,150 | -260 | +7,030 | -3,580 | -300 | +3,740 | +5,180 | +4,550 | +7,700 | +28,440 | +36,270 |
| a | +2,820 | +5,260 | +1,800 | +4,080 | +7,590 | +2,130 | +8,080 | -80 | -700 | +700 | +31,680 | +7,280 |
| sp | -3,320 | -1,060 | +420 | -6,820 | +16,400 | +11,460 | +340 | +22,380 | +8,500 | -15,080 | +33,220 | +52,580 |
| j | +15,950 | +4,900 | +4,000 | +5,250 | +7,000 | +16,750 | -15,600 | +4,000 | -700 | +850 | +42,400 | +111,500 |
| SF | -8,460 | +5,790 | +2,960 | -790 | +4,640 | +19,430 | +13,380 | +7,020 | -390 | -910 | +42,670 | +61,650 |
| OI | +22,750 | +3,820 | +7,970 | +18,960 | +4,580 | -25,840 | +1,220 | -1,760 | +25,370 | -8,990 | +48,080 | +7,270 |
| sn | +16,530 | +31,010 | +1,660 | +7,200 | +9,740 | -3,970 | -8,150 | -3,220 | -640 | -1,540 | +48,620 | +25,520 |
| l | +7,095 | +20,005 | +25,105 | +10,910 | +12,540 | -16,280 | -21,140 | +7,105 | -30 | +26,735 | +72,045 | +164,605 |
| cu | +13,250 | +15,000 | +1,300 | +9,850 | +6,000 | +13,000 | +13,750 | +22,250 | -12,250 | -8,500 | +73,650 | +145,950 |
| zn | +61,175 | +1,700 | +12,875 | +375 | +2,425 | +975 | -325 | +350 | -150 | -5,425 | +73,975 | +58,100 |
| all products | +91,145 | +57,635 | +38,580 | +16,910 | +50,630 | -29,860 | -24,150 | +47,670 | +44,310 | +65,860 | +358,730 | +1,164,365 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fpe | AP | +6,715 | -9,379 | -6,460 | +4,560 | -10,080 | -11,963 | -15,062 | -12,350 | -3,395 | -2,697 | -60,111 |
| fund_v3 | cs | -260 | +3,100 | -9,360 | +2,160 | +9,660 | -12,020 | -20,580 | -15,740 | -18,280 | +23,480 | -37,840 |
| ks_branch | al | -10,140 | +660 | +3,640 | +2,380 | -11,740 | -9,620 | +4,560 | +1,460 | -1,760 | -14,600 | -35,160 |
| china_pairs | rb | -7,200 | +1,440 | +1,440 | -7,200 | +0 | -4,500 | +720 | -1,155 | -210 | -17,415 | -34,080 |
| fund_v3 | pb | -17,400 | +400 | +1,450 | -2,500 | +5,750 | -3,950 | +7,300 | -5,950 | -1,600 | -16,650 | -33,150 |
| trading | IF | -15,330 | -18,540 | +4,380 | -375 | +240 | +165 | +4,320 | -3,540 | +1,530 | -1,125 | -28,275 |
| china_pairs | pp | +0 | -2,190 | -10,350 | -10,920 | -5,280 | +1,522 | +8,572 | -2,160 | +4,792 | -11,880 | -27,892 |
| ks_branch | hc | -1,160 | -1,760 | -1,696 | +984 | -2,536 | +1,008 | -3,456 | -5,312 | -24 | -8,400 | -22,352 |
| fund_v3 | i | +11,700 | -16,400 | +400 | -10,900 | -2,600 | -1,700 | +1,100 | -4,400 | +2,700 | -1,400 | -21,500 |
| chem_fund | pp | +645 | -4,500 | -9,488 | -10,102 | -3,885 | -1,455 | +1,680 | +1,485 | +3,368 | +4,680 | -17,572 |
| trading | IH | -16,320 | -180 | +1,875 | +150 | -1,155 | +2,415 | -1,755 | -555 | +450 | +960 | -14,115 |
| fund_v3 | y | +4,320 | +1,360 | +480 | -5,900 | -3,920 | -5,820 | -580 | -3,720 | +60 | -260 | -13,980 |
| fund_v3 | pg | -1,600 | +1,080 | -6,880 | -7,040 | -840 | +1,400 | +0 | +0 | +0 | +0 | -13,880 |
| stat_arb | br | +100 | -900 | -1,650 | -3,050 | +0 | +0 | -1,300 | +0 | -1,350 | -4,500 | -12,650 |
| fund_v3 | lh | +0 | +0 | +0 | +0 | +160 | -3,520 | -4,320 | -4,000 | -2,400 | +2,080 | -12,000 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -79,475 | -73,215 | -222,730 | -149,470 | -3.06 | -36,590 | 28 | 100% |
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
| agri_event | 26 | 20261210091234_8f0b7b90cc1f.csv | data | 8f0b7b9 | 33 | +2,875 |
| fund_v3 | 15 | 20261210091234_9bfee9a54b60.csv | data | 9bfee9a | 2 | +12 |
| stat_arb | 7 | 20261210091234_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -70 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-10): 100% of held notional benchmarked (1 contract(s) unbenchmarked); 13 contract(s) (17%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 68 forward day(s), 8 legacy day(s)
merge weights (2026-12-10): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 76 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 69 day(s), max 22,683 CNY, 1 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 29 day(s), max 9,930 CNY, 1 NEW, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-10 05:57 UTC
