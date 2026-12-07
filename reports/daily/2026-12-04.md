# Performance tracker - 2026-12-04   (reconciled through 2026-12-04)

## ALERTS
- VINTAGE agri_event: 3 historical row(s) restated (net +375 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261204091134_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-04: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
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
- BACKTEST REVISED: agri_event -- 1 mature row(s) changed since last run (net -25 CNY, largest 2026-01-06 +12015 -> +11990; first 2026-01-06, last 2026-01-06). Regeneration upstream; baseline re-set.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-04, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -55,760 | expected (1 x bt +4,798) = +4,798 | gap -60,558
  exec_cost +5,010 (slip +5,010, unbench +0) | marking -52,765 | bookdiff +20,280 (carry +0, new +20,280) | intraday +0 | offbook +0 (0 contract(s)) | residual -22,228 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -835 is held out of resid
  fees +96 | broker residual +0 -> live net -55,856

## Cumulative bridge (live since 2026-08-18, 72 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,043,159 | -74,032 | -23,160 | +110,087 | -4,008 | -50 | -835 | -46,386 | +1,004,775 | -77,977 | +15,377 | +942,175 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 72 | +942,175 | 3.50 | -330,281 | 60% |
| live net last-20d | 20 | +670,790 | 8.63 | -212,549 | 80% | (small sample)
| live net 2026-YTD | 72 | +942,175 | 3.50 | -330,281 | 60% |
| bt scaled live-to-date | 72 | +1,043,159 | 3.59 | -381,526 | 67% |
| bt scaled last-20d | 20 | +722,267 | 8.42 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 72 | +1,043,159 | 3.59 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 297 | 17.1 | -4,770 | -4,665 | -105 | -2.83 | 3 | +48 |
| 2026-11-24 | 287 | 23.9 | -9,365 | -9,605 | +240 | -4.23 | 5 | -85 |
| 2026-11-25 | 622 | 26.9 | -9,420 | -8,445 | -975 | -4.21 | 4 | +245 |
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| 2026-12-02 | 1029 | 45.0 | +5,300 | +1,542 | +3,758 | +1.20 | 3 | +395 |
| 2026-12-03 | 744 | 34.1 | +940 | -1,630 | +2,570 | +0.29 | 8 | +250 |
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| live window (72d) | 29881 | 1774.1 | +55,410 | -29,548 | +84,958 | +0.33 | 321 | +18,622 |
exec-only bps over the window: +0.51; benchmark coverage 94% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 48 | 193 | 159.9 | -43,530 | +5,490 | -38,040 | -2.38 |
| IF | 31 | 100 | 126.0 | -35,310 | +3,300 | -32,010 | -2.54 |
| rb | 60 | 2490 | 76.1 | +17,235 | +3,315 | +20,550 | +2.70 |
| CY | 54 | 397 | 43.2 | +11,975 | +7,775 | +19,750 | +4.57 |
| hc | 63 | 2734 | 88.5 | -26,585 | +7,485 | -19,100 | -2.16 |
| pg | 35 | 67 | 8.7 | +18,610 | +270 | +18,880 | +21.65 |
| al | 57 | 777 | 89.7 | +15,350 | +3,200 | +18,550 | +2.07 |
| zn | 53 | 533 | 68.6 | -15,062 | +1,375 | -13,688 | -2.00 |
| SF | 65 | 941 | 28.0 | +10,340 | +1,385 | +11,725 | +4.19 |
| bu | 63 | 691 | 32.2 | -13,355 | +1,660 | -11,695 | -3.63 |
| y | 61 | 442 | 38.6 | +8,680 | +2,890 | +11,570 | +3.00 |
| cu | 33 | 142 | 74.9 | +9,550 | +750 | +10,300 | +1.38 |
| SA | 67 | 1332 | 26.6 | +5,770 | +4,290 | +10,060 | +3.79 |
| pb | 59 | 1300 | 103.4 | +3,912 | +5,612 | +9,525 | +0.92 |
| cs | 69 | 1375 | 34.2 | +3,330 | +5,285 | +8,615 | +2.52 |
| other (39) | - | 16367 | 775.3 | -458 | +49,498 | +49,040 | +0.63 |
| all products | - | 29881 | 1774.1 | -29,548 | +103,580 | +74,032 | +0.42 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,346,265 | +251,960 | +260,679 | forward w=0.8 |
| Fundamental factor | yes | +956,406 | +645,825 | +650,795 | forward w=2 |
| Cross-product pairs | yes | +97,010 | +59,416 | +29,126 | forward w=1.5 |
| Calendar extended pool | yes | +617,370 | +45,108 | +102,745 | forward w=0.25 |
| Chemical fundamental | yes | +505,300 | +37,030 | -31,677 | forward w=1.5 |
| Agriculture event-driven | no | -2,435 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +373,588 | +38,502 | +77,334 | forward w=1 |
| Fund pipeline ensemble | yes | +2,291,966 | +11,373 | +13,572 | forward w=0.1 |
| Outright trend + basis | yes | +645,805 | +65,188 | +48,875 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +3,240 | named by no book that day or the day before |
| trading bucket | - | - | - | -690 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | +6,956 | +40,930 | -5,108 | -9,127 | -382 | +0 | +1,350 | +27,163 | +175 | +0 | +465 | -2,227 | +60,195 |
| 2026-11-24 | +39,456 | +47,220 | +4,252 | +17,995 | +810 | +0 | -11,925 | +2,664 | -10,398 | +0 | +0 | -27,820 | +62,255 |
| 2026-11-25 | -20,452 | -1,140 | -15,930 | -6,976 | -5,145 | +0 | -1,030 | -26,584 | +868 | +0 | +190 | -7,290 | -83,490 |
| 2026-11-26 | -22,456 | -78,850 | -4,598 | -23,481 | +14,992 | +0 | -8,360 | -14,846 | +13,650 | +0 | +0 | -6,737 | -130,685 |
| 2026-11-27 | +17,776 | +8,300 | -5,618 | +18,912 | +10,568 | +0 | +13,695 | +29,446 | +23,818 | +0 | +0 | -25,753 | +91,145 |
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | -9,764 | -3,190 | +8,138 | +1,774 | +6,750 | +0 | +11,630 | -7,606 | +17,130 | +0 | +0 | +13,719 | +38,580 |
| 2026-12-02 | +28,576 | -50,540 | -4,830 | +835 | +3,615 | +0 | +16,705 | +15,152 | +12,152 | +0 | +0 | -4,755 | +16,910 |
| 2026-12-03 | +13,704 | +42,370 | -5,175 | -1,148 | -202 | +0 | +320 | -5,541 | +7,495 | +0 | +0 | -1,193 | +50,630 |
| 2026-12-04 | -9,644 | -28,650 | +2,805 | +424 | -5,768 | +0 | -835 | -9,870 | -17,350 | +0 | +0 | +13,127 | -55,760 |
| sum | +83,244 | -4,660 | -6,128 | -5,787 | +14,280 | +0 | +37,380 | +10,596 | +45,252 | +0 | +655 | -67,417 | +107,415 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | -32,832 | +30,029 | +3,195 | -51,547 | -6,188 | +0 | +2,566 | -4,402 | -310 | -59,488 |
| 2026-11-24 | +19,356 | +10,510 | -4,102 | +36,252 | +1,785 | +0 | +244 | -5,380 | -5,188 | +53,478 |
| 2026-11-25 | -15,756 | +9,160 | -818 | -19,458 | -15,165 | +0 | -6,589 | +7,533 | -1,112 | -42,205 |
| 2026-11-26 | -15,384 | -38,573 | +3,840 | +11,873 | -2,040 | +0 | +11,230 | +7,113 | +7,862 | -14,078 |
| 2026-11-27 | +9,624 | -1,489 | -3,458 | +185 | -4,312 | +0 | -4,692 | -8,031 | +8,595 | -3,579 |
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +10,808 | -20,651 | +1,905 | -3,368 | +4,275 | +0 | +3,102 | -2,469 | +4,352 | -2,044 |
| 2026-12-02 | -5,564 | +19,901 | -3,442 | +1,130 | -652 | +0 | +6,916 | +1,872 | -7,955 | +12,206 |
| 2026-12-03 | +10,240 | +24,040 | +3,322 | -1,410 | -3,015 | +0 | -3,518 | +2,442 | -2,880 | +29,221 |
| 2026-12-04 | -14,696 | -26,560 | -1,980 | -557 | +4,988 | +0 | - | -18,214 | -15,830 | -72,850 |
| sum | -30,248 | +74,260 | -195 | -10,742 | -17,468 | +0 | +12,957 | -19,635 | -21,390 | -12,461 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v | +6,500 | +2,200 | -45,185 | -33,385 | -385 | -1,675 | -2,635 | -1,675 | -3,845 | -890 | -80,975 | -22,045 |
| jm | +2,310 | -11,550 | -30,690 | -25,110 | -12,600 | +4,500 | -4,500 | -2,400 | -1,830 | +14,040 | -67,830 | -53,760 |
| pp | -15,085 | -9,665 | +7,280 | +3,860 | +1,400 | -6,500 | -20,265 | -22,650 | -5,145 | +4,330 | -62,440 | -182,230 |
| i | +15,200 | -19,350 | +12,400 | -16,100 | +19,550 | -33,400 | +1,300 | -17,200 | -4,000 | -1,450 | -43,050 | +9,350 |
| IF | -5,280 | -5,280 | -21,000 | -2,340 | -10,200 | -12,000 | +12,300 | -180 | -960 | +3,300 | -41,640 | -92,220 |
| rb | +7,060 | -1,520 | -7,970 | -5,860 | -8,750 | -9,590 | -1,330 | -7,480 | +510 | +6,240 | -28,690 | +96,850 |
| PF | -440 | +6,620 | -8,370 | -11,710 | -6,890 | +670 | +2,450 | -6,800 | +70 | -180 | -24,580 | +69,840 |
| CY | +1,600 | +4,000 | +5,000 | -16,175 | -1,050 | -575 | -1,150 | -3,600 | -3,675 | +850 | -14,775 | -11,450 |
| TA | +1,220 | +5,520 | -6,810 | -4,330 | -3,620 | +1,470 | -4,360 | +1,250 | -1,050 | +2,100 | -8,610 | -88,820 |
| y | -20 | +520 | +3,940 | -1,650 | +3,060 | +2,800 | +540 | -6,520 | -6,150 | -4,680 | -8,160 | -151,250 |
| FG | -1,300 | +160 | +1,300 | +11,580 | -740 | -1,480 | -2,820 | -1,400 | -13,300 | -60 | -8,060 | +65,820 |
| pg | +19,440 | -1,140 | +2,800 | -11,020 | -880 | -1,020 | -11,180 | -10,080 | -1,780 | +6,940 | -7,920 | -18,040 |
| IH | -6,960 | +6,660 | -1,920 | +2,520 | -1,920 | -300 | -2,400 | -3,000 | +420 | -180 | -7,080 | +100,920 |
| zn | -11,625 | +25,925 | -59,725 | -26,175 | +61,175 | +1,700 | +12,875 | +375 | +2,425 | -13,500 | -6,550 | +49,175 |
| sn | -2,420 | +14,420 | -29,500 | -35,700 | +16,530 | +31,010 | +1,660 | +7,200 | +9,740 | -18,990 | -6,050 | +24,050 |
| other (29) | +48,780 | +5,985 | +32,985 | -69,535 | -20,900 | +10,310 | +22,940 | +43,565 | +53,315 | -38,940 | +88,505 | +695,770 |
| SF | +3,590 | -5,840 | -2,940 | -2,390 | -8,460 | +5,790 | +2,960 | -790 | +4,640 | +24,770 | +21,330 | +47,890 |
| CF | -8,500 | +4,100 | -1,325 | +2,100 | +6,000 | +9,000 | +2,900 | +9,375 | -325 | -1,250 | +22,075 | -57,100 |
| MA | -2,460 | -1,850 | +3,770 | +6,260 | -10 | +1,890 | +13,300 | +6,220 | +3,090 | -6,690 | +23,520 | +28,310 |
| AP | +28,210 | +3,330 | -270 | +18,990 | +7,180 | -9,040 | -6,800 | +4,560 | -10,560 | -8,940 | +26,660 | +7,750 |
| a | -290 | +1,370 | +490 | +8,070 | +2,820 | +5,260 | +1,800 | +4,080 | +7,590 | +4,670 | +35,860 | +1,820 |
| hc | -6,030 | +11,440 | +5,300 | +20,850 | +1,250 | +12,990 | -3,820 | +7,730 | -5,840 | -3,590 | +40,280 | -24,600 |
| SR | -2,120 | +18,210 | +13,930 | +19,140 | +12,290 | +5,920 | -5,590 | -9,680 | +1,750 | -11,360 | +42,490 | +128,930 |
| l | -1,635 | -2,210 | +4,420 | +22,775 | +7,095 | +20,005 | +25,105 | +10,910 | +12,540 | -37,800 | +61,205 | +130,415 |
| cu | -9,700 | +3,550 | +15,200 | -9,350 | +13,250 | +15,000 | +1,300 | +9,850 | +6,000 | +16,500 | +61,600 | +134,200 |
| j | +150 | +6,650 | +23,400 | +24,000 | +15,950 | +4,900 | +4,000 | +5,250 | +7,000 | +9,000 | +100,300 | +115,200 |
| all products | +60,195 | +62,255 | -83,490 | -130,685 | +91,145 | +57,635 | +38,580 | +16,910 | +50,630 | -55,760 | +107,415 | +1,004,775 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | 12-02 | 12-03 | 12-04 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fpe | jm | +2,205 | -11,235 | -29,574 | -23,850 | -12,600 | +4,410 | -4,365 | -2,280 | -2,280 | +14,664 | -64,905 |
| trading | IF | -660 | -8,220 | -16,920 | -390 | -15,330 | -18,540 | +4,380 | -375 | +240 | +165 | -55,650 |
| china_pairs | rb | +8,925 | -11,025 | -16,800 | -12,960 | -7,200 | +1,440 | +1,440 | -7,200 | +0 | +7,500 | -35,880 |
| china_pairs | pp | -10,920 | -9,000 | +5,340 | +0 | +0 | -2,190 | -10,350 | -10,920 | -5,280 | +9,345 | -33,975 |
| fund_v3 | v | +3,150 | +1,010 | -20,580 | -9,220 | +70 | -420 | -1,280 | -3,120 | -790 | +1,340 | -29,840 |
| fund_v3 | i | +7,800 | -9,600 | +4,600 | -9,500 | +11,700 | -16,400 | +400 | -10,900 | -2,600 | -1,100 | -25,600 |
| trading | IH | -4,440 | -9,795 | +2,910 | +480 | -16,320 | -180 | +1,875 | +150 | -1,155 | +2,115 | -24,360 |
| fund_v3 | PF | -200 | +6,120 | -7,560 | -11,160 | -9,720 | +1,600 | +1,600 | -4,200 | -460 | +0 | -23,980 |
| stat_arb | eg | +2,300 | +500 | -6,120 | -9,950 | -9,540 | +770 | -3,720 | +3,080 | -4,960 | +4,560 | -23,080 |
| stat_arb | v | +250 | +55 | -10,780 | -10,900 | -80 | +0 | +165 | +960 | -195 | -775 | -21,300 |
| chem_fund | v | +885 | +120 | -11,392 | -6,465 | -150 | -720 | -1,762 | -405 | -240 | -75 | -20,205 |
| fund_v3 | TA | +100 | +6,660 | -8,360 | -10,180 | -4,460 | +5,120 | -520 | -7,640 | -1,900 | +3,600 | -17,580 |
| chem_fund | l | -2,198 | +1,200 | +1,065 | -772 | -210 | -7,875 | -2,190 | -810 | -1,672 | -3,195 | -16,658 |
| fpe | cu | -5,250 | +3,020 | -12,420 | -2,970 | +1,525 | +280 | +0 | +610 | +0 | +0 | -15,205 |
| ks_ext | pb | +2,750 | +250 | -1,344 | -22,462 | +15,944 | -8,700 | -2,706 | +1,106 | +131 | -25 | -15,056 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -46,500 | -31,640 | -188,280 | -148,120 | -2.49 | -45,085 | 24 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,211 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +11,200 |
| stat_arb | +17,968 |
| fpe | +1,145 |
| all | +52,008 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| fpe | 2 | 20261125091202_01eab32dfcbf.csv | data | 01eab32 | 6 | +10,740 |
| stat_arb | 6 | 20261127091051_9f7e9a742805.csv | data | 9f7e9a7 | 216 | +31,548 |
| fund_v3 | 12 | 20261201091405_dde5c1c90dc9.csv | data | dde5c1c | 3 | +178 |
| agri_event | 22 | 20261204091134_8f0b7b90cc1f.csv | data | 8f0b7b9 | 3 | +375 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-04): 99% of held notional benchmarked (1 contract(s) unbenchmarked); 17 contract(s) (20%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 64 forward day(s), 8 legacy day(s)
merge weights (2026-12-04): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 72 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 64 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 13 day(s), max 7,250 CNY, fpe: 5 day(s), max 10,467 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-04 05:57 UTC
