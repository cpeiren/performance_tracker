# Performance tracker - 2026-12-01   (reconciled through 2026-12-01)

## ALERTS
- VINTAGE agri_event: 5 historical row(s) restated (net +1,000 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261201091405_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 3 historical row(s) restated (net +178 CNY, cause data, commit dde5c1c) -- kept as vintages/fund_v3/20261201091405_dde5c1c90dc9.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-01: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 2 new live-window day(s) (max |diff| 22683 CNY, first 2026-11-25); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- BACKTEST REVISED: agri_event -- 2 mature row(s) changed since last run (net -75 CNY, largest 2026-02-09 -7100 -> -7350; first 2026-02-06, last 2026-02-09). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-01: 9 unbenchmarked leg(s), -10 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-27: -17267 CNY vs trailing median |resid| 2062, offset by neither neighbour (2026-08-26 +3749, 2026-08-31 -17348) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -17267, 2026-09-01 -8190) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-01: -8190 CNY vs trailing median |resid| 2492, offset by neither neighbour (2026-08-31 -17348, 2026-09-02 -30063) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-02: -30063 CNY vs trailing median |resid| 3121, offset by neither neighbour (2026-09-01 -8190, 2026-09-03 -29049) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3941, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-01, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +27,865 | expected (1 x bt +18,378) = +18,378 | gap +9,487
  exec_cost -5,980 (slip -5,970, unbench -10) | marking -6,975 | bookdiff +0 (carry +0, new +0) | intraday +0 | offbook +0 (0 contract(s)) | residual -7,193 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +17,675 is held out of resid
  fees +1,293 | broker residual +0 -> live net +26,572

## Cumulative bridge (live since 2026-08-18, 69 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +997,773 | -62,138 | -12,620 | +89,807 | -4,008 | -50 | +17,675 | -44,160 | +982,280 | -73,581 | +15,332 | +924,031 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 69 | +924,031 | 3.55 | -330,281 | 59% |
| live net last-20d | 20 | +622,632 | 8.12 | -212,549 | 75% | (small sample)
| live net 2026-YTD | 69 | +924,031 | 3.55 | -330,281 | 59% |
| bt scaled live-to-date | 69 | +997,773 | 3.51 | -381,526 | 65% |
| bt scaled last-20d | 20 | +727,876 | 8.46 | -144,056 | 70% | (small sample)
| bt scaled 2026-YTD | 69 | +997,773 | 3.51 | -381,526 | 65% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | 689 | 27.1 | -5,590 | -6,510 | +920 | -2.45 | 3 | +1,895 |
| 2026-11-19 | 504 | 26.6 | -12,410 | -12,082 | -328 | -4.71 | 2 | +55 |
| 2026-11-20 | 485 | 23.4 | +18,405 | +17,610 | +795 | +7.95 | 2 | -25 |
| 2026-11-23 | 297 | 17.1 | -4,770 | -4,665 | -105 | -2.83 | 3 | +48 |
| 2026-11-24 | 287 | 23.9 | -9,365 | -9,605 | +240 | -4.23 | 5 | -85 |
| 2026-11-25 | 622 | 26.9 | -9,420 | -8,445 | -975 | -4.21 | 4 | +245 |
| 2026-11-26 | 581 | 24.8 | +9,135 | +5,552 | +3,582 | +3.70 | 2 | -15 |
| 2026-11-27 | 694 | 34.8 | +8,165 | +7,948 | +218 | +2.37 | 3 | -90 |
| 2026-11-30 | 508 | 37.9 | -19,920 | -20,940 | +1,020 | -5.30 | 2 | +115 |
| 2026-12-01 | 505 | 23.5 | -5,970 | -6,275 | +305 | -2.91 | 9 | -10 |
| live window (69d) | 28062 | 1693.4 | +44,160 | -34,780 | +78,940 | +0.28 | 310 | +17,978 |
exec-only bps over the window: +0.50; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 47 | 190 | 157.4 | -43,440 | +5,460 | -37,980 | -2.41 |
| IF | 29 | 96 | 121.2 | -35,250 | +3,240 | -32,010 | -2.64 |
| hc | 61 | 2428 | 78.8 | -27,730 | +6,010 | -21,720 | -2.76 |
| CY | 52 | 379 | 41.3 | +13,825 | +7,150 | +20,975 | +5.08 |
| pg | 35 | 67 | 8.7 | +18,610 | +270 | +18,880 | +21.65 |
| al | 56 | 776 | 89.6 | +15,488 | +3,212 | +18,700 | +2.09 |
| rb | 58 | 2298 | 70.3 | +14,490 | +2,225 | +16,715 | +2.38 |
| zn | 51 | 526 | 67.8 | -14,638 | +1,475 | -13,162 | -1.94 |
| y | 59 | 411 | 36.0 | +10,300 | +2,730 | +13,030 | +3.62 |
| bu | 61 | 664 | 31.0 | -14,295 | +1,690 | -12,605 | -4.06 |
| cu | 32 | 141 | 74.4 | +10,125 | +775 | +10,900 | +1.46 |
| SA | 65 | 1199 | 23.9 | +6,160 | +3,680 | +9,840 | +4.12 |
| cs | 67 | 1349 | 33.6 | +3,690 | +5,265 | +8,955 | +2.66 |
| pb | 57 | 1271 | 101.2 | +3,062 | +5,738 | +8,800 | +0.87 |
| SF | 62 | 726 | 21.6 | +7,415 | +1,130 | +8,545 | +3.95 |
| other (39) | - | 15541 | 736.6 | -2,592 | +46,868 | +44,275 | +0.60 |
| all products | - | 28062 | 1693.4 | -34,780 | +96,918 | +62,138 | +0.37 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,292,945 | +209,304 | +237,843 | forward w=0.8 |
| Fundamental factor | yes | +983,507 | +700,027 | +652,515 | forward w=2 |
| Cross-product pairs | yes | +100,410 | +64,516 | +40,270 | forward w=1.5 |
| Calendar extended pool | yes | +613,575 | +44,159 | +103,532 | forward w=0.25 |
| Chemical fundamental | yes | +507,750 | +40,706 | -32,000 | forward w=1.5 |
| Agriculture event-driven | no | -11,230 | -111,243 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +351,434 | +16,348 | +67,188 | forward w=1 |
| Fund pipeline ensemble | yes | +2,155,549 | -2,269 | +18,367 | forward w=0.1 |
| Outright trend + basis | yes | +587,880 | +36,225 | +55,700 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +3,240 | named by no book that day or the day before |
| trading bucket | - | - | - | -15,154 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | -42,252 | +43,890 | +8,482 | +6,179 | -2,985 | +0 | +4,010 | +14,961 | -5,422 | +0 | +0 | +14,027 | +40,890 |
| 2026-11-19 | +1,716 | +131,140 | +22,200 | +7,641 | -17,880 | +0 | -5,440 | -58,952 | -6,205 | +0 | +0 | +14,230 | +88,450 |
| 2026-11-20 | +10,400 | -24,460 | +11,348 | +35,759 | +1,958 | +0 | +4,215 | -37,628 | +3,755 | +0 | +0 | -4,381 | +965 |
| 2026-11-23 | +6,956 | +40,930 | -5,108 | -9,127 | -382 | +0 | +1,350 | +27,163 | +175 | +0 | +465 | -2,227 | +60,195 |
| 2026-11-24 | +39,456 | +47,220 | +4,252 | +17,995 | +810 | +0 | -11,925 | +2,664 | -10,398 | +0 | +0 | -27,820 | +62,255 |
| 2026-11-25 | -20,452 | -1,140 | -15,930 | -6,976 | -5,145 | +0 | -1,030 | -26,584 | +868 | +0 | +190 | -7,290 | -83,490 |
| 2026-11-26 | -22,456 | -78,850 | -4,598 | -23,481 | +14,992 | +0 | -8,360 | -14,846 | +13,650 | +0 | +0 | -6,737 | -130,685 |
| 2026-11-27 | +17,776 | +8,300 | -5,618 | +18,912 | +10,568 | +0 | +13,695 | +29,446 | +23,818 | +0 | +0 | -25,753 | +91,145 |
| 2026-11-30 | +39,092 | +18,890 | +19,935 | -4,995 | -10,958 | +0 | +15,830 | +618 | -2,288 | +0 | +0 | -18,490 | +57,635 |
| 2026-12-01 | +36 | -38,290 | +12,082 | +2,673 | +4,072 | +0 | +17,675 | -3,070 | +26,252 | +0 | +0 | +6,433 | +27,865 |
| sum | +30,272 | +147,630 | +47,048 | +44,579 | -4,950 | +0 | +30,020 | -66,228 | +44,205 | +0 | +655 | -58,005 | +215,225 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-18 | -1,864 | +30,364 | +8,272 | +3,881 | -11,250 | +0 | +875 | +887 | +5,092 | +36,258 |
| 2026-11-19 | +11,768 | -56,964 | -1,770 | -1,804 | +13,560 | +0 | +10,834 | -837 | -7,542 | -32,755 |
| 2026-11-20 | +8,180 | +5,493 | -5,160 | +22,800 | -4,792 | +0 | -7,820 | +25,556 | +4,528 | +48,784 |
| 2026-11-23 | -32,832 | +30,029 | +3,195 | -51,547 | -6,188 | +0 | +2,566 | -4,402 | -310 | -59,488 |
| 2026-11-24 | +19,356 | +10,510 | -4,102 | +36,252 | +1,785 | +0 | +244 | -5,380 | -5,188 | +53,478 |
| 2026-11-25 | -15,756 | +9,160 | -818 | -19,458 | -15,165 | +0 | -6,589 | +7,533 | -1,112 | -42,205 |
| 2026-11-26 | -15,384 | -38,573 | +3,840 | +11,873 | -2,040 | +0 | +11,230 | +7,113 | +7,862 | -14,078 |
| 2026-11-27 | +9,624 | -1,489 | -3,458 | +185 | -4,312 | +0 | -4,692 | -8,031 | +8,595 | -3,579 |
| 2026-11-30 | +3,956 | +67,891 | +1,342 | +16,158 | +2,858 | +0 | +3,698 | -99 | -8,925 | +86,878 |
| 2026-12-01 | +20,608 | -55,751 | +5,850 | -2,469 | +1,598 | +0 | - | +2,068 | +13,475 | -14,621 |
| sum | +7,656 | +671 | +7,192 | +15,871 | -23,948 | +0 | +10,345 | +24,408 | +16,475 | +58,671 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pp | -10,520 | -22,405 | +7,430 | -15,085 | -9,665 | +7,280 | +3,860 | +1,400 | -6,500 | -44,110 | -88,315 | -182,610 |
| jm | +30,450 | +10,560 | -24,420 | +2,310 | -11,550 | -30,690 | -25,110 | -12,600 | +4,500 | -13,500 | -70,050 | -72,570 |
| i | +2,700 | -9,050 | -23,450 | +15,200 | -19,350 | +12,400 | -16,100 | +19,550 | -33,400 | -4,000 | -55,500 | +26,700 |
| v | +11,315 | +19,040 | +2,630 | +6,500 | +2,200 | -45,185 | -33,385 | -385 | -1,675 | -3,655 | -42,600 | -16,655 |
| IF | +2,640 | +2,400 | +6,240 | -5,280 | -5,280 | -21,000 | -2,340 | -10,200 | -12,000 | +9,960 | -34,860 | -96,720 |
| al | -42,900 | -4,400 | +2,300 | +35,100 | +2,500 | +27,525 | -21,550 | -37,950 | +7,100 | +2,225 | -30,050 | +287,650 |
| sn | -5,320 | -3,760 | -19,540 | -2,420 | +14,420 | -29,500 | -35,700 | +16,530 | +31,010 | +6,260 | -28,020 | +30,700 |
| TA | -2,350 | +1,840 | -5,570 | +1,220 | +5,520 | -6,810 | -4,330 | -3,620 | +1,470 | -5,750 | -18,380 | -92,510 |
| sp | +60 | +9,920 | +1,520 | -1,940 | -5,940 | -16,160 | +1,140 | -3,320 | -1,060 | -1,300 | -17,080 | +13,680 |
| y | -9,510 | -8,910 | -2,840 | -20 | +520 | +3,940 | -1,650 | +3,060 | +2,800 | -810 | -13,420 | -135,250 |
| eb | -8,020 | -5,980 | -2,370 | -8,030 | -5,800 | +4,925 | +3,430 | +790 | -495 | +11,115 | -10,435 | +6,735 |
| PF | +6,820 | +9,510 | -5,080 | -440 | +6,620 | -8,370 | -11,710 | -6,890 | +670 | -670 | -9,540 | +73,630 |
| SF | +420 | +3,090 | -5,260 | +3,590 | -5,840 | -2,940 | -2,390 | -8,460 | +5,790 | +2,920 | -9,080 | +19,230 |
| SH | -1,680 | -330 | +2,910 | +5,190 | -1,350 | -6,480 | -600 | +900 | -5,130 | +2,550 | -4,020 | +32,130 |
| br | +1,800 | +650 | -3,650 | +4,800 | +3,850 | -1,100 | -4,100 | -50 | -650 | -5,400 | -3,850 | -24,475 |
| other (29) | +10,710 | +64,665 | +1,245 | +51,535 | +40,230 | -22,930 | -51,135 | +64,485 | +1,570 | -12,985 | +147,390 | +447,370 |
| MA | -1,560 | -5,040 | +1,300 | -2,460 | -1,850 | +3,770 | +6,260 | -10 | +1,890 | +17,820 | +20,120 | +30,210 |
| CF | +7,675 | -4,725 | +4,475 | -8,500 | +4,100 | -1,325 | +2,100 | +6,000 | +9,000 | +4,850 | +23,650 | -62,950 |
| rb | -10,360 | +39,310 | +29,820 | +7,060 | -1,520 | -7,970 | -5,860 | -8,750 | -9,590 | -7,450 | +24,690 | +91,460 |
| IH | +5,040 | +3,780 | +25,140 | -6,960 | +6,660 | -1,920 | +2,520 | -1,920 | -300 | -2,400 | +29,640 | +103,680 |
| OI | +2,370 | -3,540 | +1,000 | -1,840 | +6,140 | -3,200 | -11,450 | +22,750 | +3,820 | +17,350 | +33,400 | +3,110 |
| hc | +12,830 | -6,590 | -5,010 | -6,030 | +11,440 | +5,300 | +20,850 | +1,250 | +12,990 | +5,540 | +52,570 | -13,540 |
| SR | +28,720 | -10,760 | -8,520 | -2,120 | +18,210 | +13,930 | +19,140 | +12,290 | +5,920 | -10,310 | +66,500 | +143,500 |
| cu | +18,200 | +21,600 | -7,700 | -9,700 | +3,550 | +15,200 | -9,350 | +13,250 | +15,000 | +10,050 | +70,100 | +110,600 |
| j | -11,700 | -6,700 | +26,750 | +150 | +6,650 | +23,400 | +24,000 | +15,950 | +4,900 | +7,500 | +90,900 | +97,450 |
| l | +3,060 | -5,725 | +1,615 | -1,635 | -2,210 | +4,420 | +22,775 | +7,095 | +20,005 | +42,065 | +91,465 | +161,725 |
| all products | +40,890 | +88,450 | +965 | +60,195 | +62,255 | -83,490 | -130,685 | +91,145 | +57,635 | +27,865 | +215,225 | +982,280 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 11-18 | 11-19 | 11-20 | 11-23 | 11-24 | 11-25 | 11-26 | 11-27 | 11-30 | 12-01 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fpe | jm | +29,928 | +10,944 | -23,976 | +2,205 | -11,235 | -29,574 | -23,850 | -12,600 | +4,410 | -13,095 | -66,843 |
| trading | IF | +165 | +300 | +780 | -660 | -8,220 | -16,920 | -390 | -15,330 | -18,540 | +4,995 | -53,820 |
| ks_branch | al | -45,320 | -22,620 | +5,760 | +32,520 | +4,920 | -7,080 | -14,640 | -10,140 | +660 | +2,380 | -53,560 |
| china_pairs | pp | -5,460 | -13,860 | +4,620 | -10,920 | -9,000 | +5,340 | +0 | +0 | -2,190 | -18,855 | -50,325 |
| ks_branch | cu | -6,120 | -6,840 | -3,320 | -24,320 | +6,720 | -21,960 | -8,360 | +5,200 | +13,200 | +9,480 | -36,320 |
| fpe | cu | +14,630 | -20,700 | -9,900 | -5,250 | +3,020 | -12,420 | -2,970 | +1,525 | +280 | +0 | -31,785 |
| fpe | sn | -7,820 | -11,308 | -11,550 | -1,076 | +8,076 | -16,380 | -15,740 | +8,091 | +13,509 | +3,288 | -30,910 |
| fund_v3 | i | +900 | -4,300 | -10,500 | +7,800 | -9,600 | +4,600 | -9,500 | +11,700 | -16,400 | -1,400 | -26,700 |
| fund_v3 | p | -10,040 | -9,240 | -840 | -7,160 | -1,760 | +7,400 | -1,200 | +2,580 | -880 | -3,480 | -24,620 |
| chem_fund | pp | -3,788 | -10,778 | +3,232 | -5,370 | -405 | +7,192 | +7,800 | +645 | -4,500 | -18,158 | -24,128 |
| china_pairs | y | -10,440 | -9,180 | -2,355 | -615 | +480 | +735 | -75 | -1,620 | -1,020 | -30 | -24,120 |
| fpe | i | +665 | -4,620 | -9,525 | +5,080 | -7,560 | +2,460 | -6,765 | +7,440 | -10,540 | -140 | -23,505 |
| fund_v3 | SF | +340 | +3,740 | -5,840 | +5,180 | -7,100 | -3,360 | -5,060 | -11,580 | +1,140 | +280 | -22,260 |
| trading | IH | +180 | +135 | +4,485 | -4,440 | -9,795 | +2,910 | +480 | -16,320 | -180 | +2,070 | -20,475 |
| ks_branch | zn | +1,960 | -300 | -4,580 | -5,200 | +2,580 | +440 | -10,980 | -1,200 | -4,940 | +2,740 | -19,480 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -54,970 | -47,170 | -197,150 | -148,495 | -2.37 | -55,970 | 21 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,210 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +10,800 |
| stat_arb | +17,968 |
| fpe | +1,145 |
| all | +51,609 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| chem_fund | 4 | 20261117091502_f7a9729c0604.csv | code | f7a9729 | 1 | +170 |
| fpe | 2 | 20261125091202_01eab32dfcbf.csv | data | 01eab32 | 6 | +10,740 |
| stat_arb | 6 | 20261127091051_9f7e9a742805.csv | data | 9f7e9a7 | 216 | +31,548 |
| agri_event | 20 | 20261201091405_8f0b7b90cc1f.csv | data | 8f0b7b9 | 5 | +1,000 |
| fund_v3 | 12 | 20261201091405_dde5c1c90dc9.csv | data | dde5c1c | 3 | +178 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-01): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 14 contract(s) (17%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1 (since 2026-09-09)
regime: forward (merged weighted book) since 2026-08-31; 61 forward day(s), 8 legacy day(s)
merge weights (2026-12-01): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 69 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 64 day(s), max 22,683 CNY, 2 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 13 day(s), max 7,250 CNY, fpe: 5 day(s), max 10,467 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-01 05:57 UTC
