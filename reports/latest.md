# Performance tracker - 2026-12-09   (reconciled through 2026-12-09)

## ALERTS
- VINTAGE agri_event: 25 historical row(s) restated (net -12,415 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261209091905_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 5 historical row(s) restated (net -131 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261209091905_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-09: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 2 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-01); the bridge keeps the pins.
- BT REVISED vs PINS: agri_event current history differs from pinned as-shipped values on 21 new live-window day(s) (max |diff| 9430 CNY, first 2026-09-14); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- BACKTEST REVISED: agri_event -- 1 mature row(s) changed since last run (net -125 CNY, largest 2026-04-02 -9545 -> -9670; first 2026-04-02, last 2026-04-02). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-09: 4 unbenchmarked leg(s), +165 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-09, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +96,645 | expected (1 x bt +22,658) = +22,658 | gap +73,987
  exec_cost +2,580 (slip +2,415, unbench +165) | marking +73,075 | bookdiff +0 (carry +0, new +0) | intraday +0 | offbook +0 (0 contract(s)) | residual -6,533 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +10,025 is held out of resid
  fees +1,449 | broker residual +0 -> live net +95,196

## Cumulative bridge (live since 2026-08-18, 75 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,075,423 | -105,495 | +108,200 | +103,847 | +2,047 | +1,450 | +10,025 | -44,657 | +1,150,840 | -83,832 | +15,388 | +1,082,396 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 75 | +1,082,396 | 3.89 | -330,281 | 60% |
| live net last-20d | 20 | +674,927 | 8.64 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 75 | +1,082,396 | 3.89 | -330,281 | 60% |
| bt scaled live-to-date | 75 | +1,075,423 | 3.61 | -381,526 | 67% |
| bt scaled last-20d | 20 | +604,172 | 7.55 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 75 | +1,075,423 | 3.61 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| live window (75d) | 32582 | 1904.4 | +86,125 | -10,228 | +96,352 | +0.49 | 360 | +19,370 |
exec-only bps over the window: +0.54; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 51 | 209 | 173.2 | -44,310 | +5,160 | -39,150 | -2.26 |
| IF | 34 | 105 | 131.9 | -36,450 | +3,510 | -32,940 | -2.50 |
| rb | 63 | 2647 | 80.9 | +23,300 | +4,420 | +27,720 | +3.43 |
| pg | 36 | 69 | 8.9 | +22,310 | +330 | +22,640 | +25.33 |
| al | 60 | 859 | 97.9 | +18,612 | +3,388 | +22,000 | +2.25 |
| CY | 57 | 430 | 46.7 | +12,175 | +8,900 | +21,075 | +4.52 |
| hc | 66 | 2868 | 92.8 | -27,190 | +7,450 | -19,740 | -2.13 |
| zn | 55 | 550 | 70.6 | -16,825 | +1,212 | -15,612 | -2.21 |
| y | 64 | 465 | 40.5 | +11,815 | +2,875 | +14,690 | +3.62 |
| SF | 68 | 1216 | 35.9 | +10,130 | +1,140 | +11,270 | +3.14 |
| pb | 62 | 1356 | 107.7 | +3,475 | +7,675 | +11,150 | +1.04 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| SA | 70 | 1371 | 27.3 | +6,000 | +4,180 | +10,180 | +3.72 |
| bu | 66 | 749 | 34.6 | -11,685 | +1,785 | -9,900 | -2.86 |
| pp | 69 | 512 | 22.5 | +8,050 | +775 | +8,825 | +3.91 |
| other (39) | - | 19034 | 857.8 | +815 | +62,172 | +62,988 | +0.73 |
| all products | - | 32582 | 1904.4 | -10,228 | +115,722 | +105,495 | +0.55 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,504,750 | +378,748 | +391,811 | forward w=0.8 |
| Fundamental factor | yes | +931,047 | +595,164 | +643,685 | forward w=2 |
| Cross-product pairs | yes | +97,915 | +60,773 | +35,426 | forward w=1.5 |
| Calendar extended pool | yes | +606,850 | +42,478 | +110,035 | forward w=0.25 |
| Chemical fundamental | yes | +507,355 | +40,113 | -14,194 | forward w=1.5 |
| Agriculture event-driven | no | -47,505 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +373,508 | +38,422 | +83,858 | forward w=1 |
| Fund pipeline ensemble | yes | +1,903,451 | -25,950 | +7,889 | forward w=0.1 |
| Outright trend + basis | yes | +629,265 | +56,918 | +63,135 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -26,322 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | -22,456 | -78,850 | -4,598 | -23,481 | +14,992 | +0 | -8,360 | -14,846 | +13,650 | +0 | +0 | -6,737 | -130,685 |
| 2026-11-27 | +17,776 | +8,300 | -5,618 | +18,912 | +10,568 | +0 | +13,695 | +29,446 | +23,818 | +0 | +0 | -25,753 | +91,145 |
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +26,660 | +19,860 | +3,502 | +2,219 | +15,668 | +0 | +10,025 | +5,206 | +272 | +0 | +0 | +13,233 | +96,645 |
| sum | +188,416 | -98,780 | +16,958 | -130 | +36,480 | +0 | +55,510 | +1,670 | +68,867 | +0 | +1,500 | -55,972 | +214,520 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-26 | -15,384 | -38,573 | +3,840 | +11,873 | -2,040 | +0 | +11,230 | +7,113 | +7,862 | -14,078 |
| 2026-11-27 | +9,624 | -1,489 | -3,458 | +185 | -4,312 | +0 | -4,692 | -8,031 | +8,595 | -3,579 |
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,962 | +16,130 | +17,745 | +24,871 |
| 2026-12-09 | +24,848 | +17,771 | +3,518 | +1,106 | +11,235 | +0 | - | +3,866 | -11,615 | +50,729 |
| sum | +3,328 | +68,111 | +6,472 | +34,189 | +16,500 | +0 | +12,482 | +14,254 | +7,750 | +163,086 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i | -16,100 | +19,550 | -33,400 | +1,300 | -17,200 | -4,000 | -3,100 | +1,700 | +1,100 | +1,200 | -48,950 | +11,700 |
| cs | -4,360 | +2,360 | +3,660 | -18,220 | +2,620 | +6,270 | -12,890 | -14,490 | -6,500 | -5,000 | -46,550 | +149,420 |
| al | -21,550 | -37,950 | +7,100 | +5,825 | -4,875 | -10,625 | -2,350 | +9,300 | +27,000 | -16,100 | -44,225 | +293,600 |
| AP | +18,990 | +7,180 | -9,040 | -6,800 | +4,560 | -10,560 | -12,390 | -14,640 | -13,000 | -7,490 | -43,190 | -30,830 |
| v | -33,385 | -385 | -1,675 | -2,635 | -1,675 | -3,845 | -330 | +1,415 | +6,315 | -675 | -36,875 | -14,430 |
| pg | -11,020 | -880 | -1,020 | -11,180 | -10,080 | -1,780 | +640 | +3,480 | -1,440 | -2,380 | -35,660 | -24,680 |
| pp | +3,860 | +1,400 | -6,500 | -20,265 | -22,650 | -5,145 | -3,655 | +4,325 | +1,725 | +14,135 | -32,770 | -170,030 |
| pb | -21,600 | -1,400 | -7,750 | -700 | -1,500 | +6,400 | -3,850 | +5,050 | -8,300 | +2,875 | -30,775 | +45,375 |
| rb | -5,860 | -8,750 | -9,590 | -1,330 | -7,480 | +510 | -3,520 | +6,620 | -2,000 | +5,190 | -26,210 | +96,900 |
| ni | -12,570 | -19,040 | +2,700 | +420 | -16,810 | +10,050 | +6,870 | +4,970 | +3,350 | -800 | -20,860 | +7,610 |
| PF | -11,710 | -6,890 | +670 | +2,450 | -6,800 | +70 | -510 | -1,640 | +1,770 | +2,520 | -20,070 | +72,160 |
| y | -1,650 | +3,060 | +2,800 | +540 | -6,520 | -6,150 | -3,970 | +320 | -3,160 | -1,820 | -16,550 | -155,200 |
| jm | -25,110 | -12,600 | +4,500 | -4,500 | -2,400 | -1,830 | +4,320 | +23,250 | +0 | +0 | -14,370 | -40,230 |
| br | -4,100 | -50 | -650 | -1,700 | -3,550 | +1,000 | +2,250 | -750 | -4,000 | -650 | -12,200 | -26,475 |
| TA | -4,330 | -3,620 | +1,470 | -4,360 | +1,250 | -1,050 | +2,850 | -980 | -3,070 | +590 | -11,250 | -91,530 |
| other (29) | -670 | +38,410 | +46,275 | +46,385 | +62,575 | +27,020 | -19,810 | -61,705 | -39,045 | +54,600 | +154,035 | +262,305 |
| FG | +11,580 | -740 | -1,480 | -2,820 | -1,400 | -13,300 | -1,740 | +6,180 | +20,480 | +11,380 | +28,140 | +102,180 |
| m | +2,280 | +230 | +4,150 | -260 | +7,030 | -3,580 | -300 | +3,740 | +5,180 | +9,770 | +28,240 | +33,790 |
| a | +8,070 | +2,820 | +5,260 | +1,800 | +4,080 | +7,590 | +2,130 | +8,080 | -80 | -910 | +38,840 | +6,370 |
| SF | -2,390 | -8,460 | +5,790 | +2,960 | -790 | +4,640 | +19,430 | +13,380 | +7,020 | +570 | +42,150 | +63,520 |
| zn | -26,175 | +61,175 | +1,700 | +12,875 | +375 | +2,425 | +975 | -325 | +350 | -2,900 | +50,475 | +60,775 |
| OI | -11,450 | +22,750 | +3,820 | +7,970 | +18,960 | +4,580 | -25,840 | +1,220 | -1,760 | +32,840 | +53,090 | +23,730 |
| sp | +1,140 | -3,320 | -1,060 | +420 | -6,820 | +16,400 | +11,460 | +340 | +22,380 | +15,180 | +56,120 | +74,340 |
| j | +24,000 | +15,950 | +4,900 | +4,000 | +5,250 | +7,000 | +16,750 | -15,600 | +4,000 | -700 | +65,550 | +110,650 |
| cu | -9,350 | +13,250 | +15,000 | +1,300 | +9,850 | +6,000 | +13,000 | +13,750 | +22,250 | -19,250 | +65,800 | +147,450 |
| l | +22,775 | +7,095 | +20,005 | +25,105 | +10,910 | +12,540 | -16,280 | -21,140 | +7,105 | +4,470 | +72,585 | +142,370 |
| all products | -130,685 | +91,145 | +57,635 | +38,580 | +16,910 | +50,630 | -29,860 | -24,150 | +47,670 | +96,645 | +214,520 | +1,150,840 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 12-07 | 12-08 | 12-09 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | cs | -2,660 | -260 | +3,100 | -9,360 | +2,160 | +9,660 | -12,020 | -20,580 | -15,740 | -7,640 | -53,340 |
| fpe | AP | +17,935 | +6,715 | -9,379 | -6,460 | +4,560 | -10,080 | -11,963 | -15,062 | -12,350 | -7,372 | -43,456 |
| ks_branch | al | -14,640 | -10,140 | +660 | +3,640 | +2,380 | -11,740 | -9,620 | +4,560 | +1,460 | -9,400 | -42,840 |
| china_pairs | rb | -12,960 | -7,200 | +1,440 | +1,440 | -7,200 | +0 | -4,500 | +720 | -1,155 | +210 | -29,205 |
| fund_v3 | i | -9,500 | +11,700 | -16,400 | +400 | -10,900 | -2,600 | -1,700 | +1,100 | -4,400 | +6,300 | -26,000 |
| trading | IF | -390 | -15,330 | -18,540 | +4,380 | -375 | +240 | +165 | +4,320 | -3,540 | +3,390 | -25,680 |
| fund_v3 | PF | -11,160 | -9,720 | +1,600 | +1,600 | -4,200 | -460 | +0 | -940 | -680 | +720 | -23,240 |
| fund_v3 | p | -1,200 | +2,580 | -880 | -3,600 | +6,320 | +2,960 | -3,320 | +440 | -12,360 | -10,560 | -19,620 |
| fund_v3 | pg | -5,600 | -1,600 | +1,080 | -6,880 | -7,040 | -840 | +1,400 | +0 | +0 | +0 | -19,480 |
| fund_v3 | TA | -10,180 | -4,460 | +5,120 | -520 | -7,640 | -1,900 | +2,160 | +2,160 | +660 | -3,000 | -17,600 |
| fund_v3 | lh | +0 | +0 | +0 | +0 | +0 | +160 | -3,520 | -4,320 | -4,000 | -5,600 | -17,280 |
| stat_arb | eg | -9,950 | -9,540 | +770 | -3,720 | +3,080 | -4,960 | +1,680 | +1,920 | +2,220 | +1,860 | -16,640 |
| stat_arb | pg | -5,000 | -720 | +220 | -4,300 | -3,040 | -940 | -760 | +1,880 | -1,440 | -2,380 | -16,480 |
| ks_ext | pb | -22,462 | +15,944 | -8,700 | -2,706 | +1,106 | +131 | +100 | +2,138 | -2,012 | +506 | -15,956 |
| fund_v3 | y | -900 | +4,320 | +1,360 | +480 | -5,900 | -3,920 | -5,820 | -580 | -3,720 | -440 | -15,120 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -91,095 | -72,505 | -233,225 | -148,070 | -3.25 | -69,515 | 27 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,266 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +11,125 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +52,221 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| stat_arb | 6 | 20261127091051_9f7e9a742805.csv | data | 9f7e9a7 | 216 | +31,548 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| agri_event | 25 | 20261209091905_8f0b7b90cc1f.csv | data | 8f0b7b9 | 25 | -12,415 |
| fund_v3 | 14 | 20261209091905_9bfee9a54b60.csv | data | 9bfee9a | 5 | -131 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-09): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 14 contract(s) (19%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 67 forward day(s), 8 legacy day(s)
merge weights (2026-12-09): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 75 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 68 day(s), max 22,683 CNY, 2 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 34 day(s), max 9,430 CNY, 21 NEW, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-09 05:57 UTC
