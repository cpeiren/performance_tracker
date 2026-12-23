# Performance tracker - 2026-12-23   (reconciled through 2026-12-23)

## ALERTS
- VINTAGE agri_event: 7 historical row(s) restated (net -5,375 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261223091406_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-23: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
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
- BACKTEST REVISED: agri_event -- 7 mature row(s) changed since last run (net -5375 CNY, largest 2026-02-24 +50705 -> +47280; first 2026-02-09, last 2026-02-25). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-23: 5 unbenchmarked leg(s), -65 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-12-18: +74425 CNY vs trailing median |resid| 9732, offset by neither neighbour (2026-12-17 +1356, 2026-12-21 +34265) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-23, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +85,580 | expected (1.6 x bt -15,105) = -24,167 | gap +109,747
  exec_cost +3,245 (slip +3,310, unbench -65) | marking +100,495 | bookdiff +2,060 (carry -1,298, new +3,358) | intraday +2,306 | offbook +0 (0 contract(s)) | residual -2,813 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +10,944 is held out of resid
  fees +1,087 | broker residual +0 -> live net +84,493

## Cumulative bridge (live since 2026-08-18, 85 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,005,314 | -158,575 | +78,685 | +107,496 | -4,220 | +1,450 | +10,944 | +91,216 | +1,132,310 | -109,441 | +20,192 | +1,043,061 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 85 | +1,043,061 | 3.36 | -330,281 | 60% |
| live net last-20d | 20 | +163,420 | 2.20 | -219,669 | 65% | (small sample)
| live net 2026-YTD | 85 | +1,043,061 | 3.36 | -330,281 | 60% |
| bt scaled live-to-date | 85 | +1,005,314 | 2.97 | -381,526 | 62% |
| bt scaled last-20d | 20 | +90,203 | 1.15 | -246,397 | 50% | (small sample)
| bt scaled 2026-YTD | 85 | +1,005,314 | 2.97 | -381,526 | 62% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| 2026-12-21 | 1129 | 74.6 | +15,545 | +10,175 | +5,370 | +2.32 | 10 | +905 |
| 2026-12-22 | 785 | 45.4 | -8,705 | -11,020 | +2,315 | -1.94 | 5 | -22 |
| 2026-12-23 | 385 | 32.4 | +3,310 | +1,500 | +1,810 | +1.06 | 5 | -65 |
| live window (85d) | 42806 | 2473.2 | +133,280 | -8,110 | +141,390 | +0.58 | 431 | +25,295 |
exec-only bps over the window: +0.61; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 60 | 276 | 227.6 | -62,280 | +7,320 | -54,960 | -2.41 |
| IF | 42 | 150 | 184.3 | -34,170 | +4,380 | -29,790 | -1.62 |
| CY | 66 | 521 | 56.1 | +14,825 | +11,950 | +26,775 | +4.77 |
| CJ | 9 | 46 | 1.2 | +26,700 | -475 | +26,225 | +211.90 |
| rb | 72 | 3371 | 102.3 | +21,800 | +3,960 | +25,760 | +2.52 |
| y | 73 | 548 | 47.4 | +18,665 | +3,565 | +22,230 | +4.69 |
| zn | 65 | 872 | 108.2 | -25,800 | +4,400 | -21,400 | -1.98 |
| pg | 41 | 80 | 10.1 | +19,710 | +940 | +20,650 | +20.38 |
| SA | 80 | 2141 | 42.7 | +11,620 | +8,520 | +20,140 | +4.72 |
| pb | 72 | 1758 | 138.8 | +5,362 | +12,612 | +17,975 | +1.29 |
| hc | 76 | 3422 | 110.1 | -28,755 | +11,005 | -17,750 | -1.61 |
| al | 67 | 996 | 111.2 | +10,450 | +5,338 | +15,788 | +1.42 |
| pp | 79 | 750 | 33.2 | +10,705 | +1,875 | +12,580 | +3.79 |
| sp | 76 | 731 | 34.5 | +7,200 | +4,200 | +11,400 | +3.31 |
| FG | 84 | 2179 | 38.9 | +2,700 | +8,690 | +11,390 | +2.93 |
| other (40) | - | 24965 | 1226.7 | -6,842 | +78,405 | +71,562 | +0.58 |
| all products | - | 42806 | 2473.2 | -8,110 | +166,685 | +158,575 | +0.64 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,573,695 | +403,394 | +421,222 | forward w=0.8 |
| Fundamental factor | yes | +929,052 | +432,253 | +628,663 | forward w=2 |
| Cross-product pairs | yes | +79,485 | +44,343 | +4,663 | forward w=1.5 |
| Calendar extended pool | yes | +604,510 | +36,438 | +52,051 | forward w=0.25 |
| Chemical fundamental | yes | +531,770 | +86,343 | -358 | forward w=1.5 |
| Agriculture event-driven | no | -53,060 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +360,203 | +9,612 | +87,224 | forward w=1 |
| Fund pipeline ensemble | yes | +2,375,794 | +40,067 | +44,149 | forward w=0.1 |
| Outright trend + basis | yes | +616,280 | +66,001 | +85,637 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,620 | named by no book that day or the day before |
| trading bucket | - | - | - | -46,337 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | +7,130 | -42,384 | -3,936 | -4,410 | +38,340 | +0 | -12,688 | +25,343 | +28,620 | +0 | -210 | -15,010 | +20,795 |
| 2026-12-21 | +8,192 | +672 | +1,728 | -13,454 | -20,496 | +0 | -34,088 | +7,013 | -884 | +0 | +90 | -1,933 | -53,160 |
| 2026-12-22 | -10,886 | -72,816 | +5,448 | +5,976 | -3,648 | +0 | -5,024 | -10,665 | -4,284 | +0 | +0 | +5,109 | -90,790 |
| 2026-12-23 | -2,650 | +62,416 | -6,852 | -3,548 | +2,592 | +0 | +10,944 | +3,503 | +7,392 | +0 | +0 | +11,782 | +85,580 |
| sum | +41,295 | +11,008 | -29,262 | -59,399 | +20,646 | +0 | +9,450 | +36,779 | +19,022 | +0 | -120 | -15,614 | +33,805 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +51,904 | +90,831 | +4,968 | -3,736 | -5,100 | +0 | -16,426 | +11,903 | -6,560 | +127,784 |
| 2026-12-21 | -38,451 | +26,195 | -1,884 | -3,276 | +11,508 | +0 | +5,786 | +4,194 | +1,404 | +5,476 |
| 2026-12-22 | +12,704 | -27,255 | -1,572 | +5,032 | -11,016 | +0 | +10,320 | -30,601 | -3,288 | -45,676 |
| 2026-12-23 | +8,672 | +70,340 | -5,628 | +7,358 | -9,996 | +0 | - | +5,299 | +10,976 | +87,021 |
| sum | -2,283 | +135,400 | -8,745 | -54,320 | -32,451 | +0 | +28,740 | -29,239 | +9,938 | +47,041 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zn | -6,475 | +12,000 | +17,725 | +29,475 | -30,500 | -48,550 | -43,725 | -25,175 | -1,450 | +2,750 | -93,925 | -30,400 |
| FG | +3,980 | +1,820 | +6,140 | -340 | -22,600 | -8,420 | -11,660 | -21,220 | -15,740 | -2,320 | -70,360 | +27,480 |
| rb | -8,890 | -27,750 | -45,780 | -2,600 | +32,650 | -1,380 | -1,470 | +5,870 | +7,380 | -26,730 | -68,700 | +27,330 |
| pg | +780 | -480 | +4,460 | +0 | -9,080 | -25,540 | -35,700 | +780 | +3,840 | -5,100 | -66,040 | -90,460 |
| pb | -19,825 | -13,200 | +26,625 | +17,225 | -6,950 | -31,925 | +26,875 | -46,150 | -34,725 | +46,050 | -36,000 | +5,525 |
| eb | -325 | +1,875 | -20,610 | -35 | +2,805 | +1,105 | +7,120 | -2,615 | -11,420 | -8,290 | -30,390 | -20,440 |
| CY | -6,000 | -14,075 | +1,225 | -7,325 | -1,025 | +0 | +2,025 | -1,400 | -750 | -1,525 | -28,850 | -23,000 |
| UR | +980 | -680 | -2,560 | -2,140 | +380 | +260 | -2,760 | -5,420 | -4,600 | -3,520 | -20,060 | -16,100 |
| v | +6,325 | +2,890 | +3,135 | +4,560 | -4,760 | -32,005 | +4,920 | +5,715 | -3,340 | -5,235 | -17,795 | -33,695 |
| j | +550 | -250 | +1,250 | +600 | -4,300 | +3,500 | -9,600 | -6,300 | +0 | +0 | -14,550 | +96,100 |
| SF | +2,160 | -1,650 | +1,480 | +2,150 | +9,850 | -14,110 | +150 | -5,510 | -5,980 | -1,760 | -13,220 | +49,340 |
| SR | +1,940 | -940 | +7,600 | -5,870 | -21,630 | +8,020 | +15,750 | +3,640 | -15,930 | -5,630 | -13,050 | +117,020 |
| a | +500 | -5,430 | +150 | -3,480 | +580 | +2,630 | -830 | -580 | -3,280 | -2,820 | -12,560 | -5,980 |
| CJ | -225 | -200 | -525 | -650 | -1,050 | -950 | +350 | -6,100 | -5,400 | +2,600 | -12,150 | -10,500 |
| fu | +900 | +3,270 | -3,540 | -2,040 | +8,570 | -10,650 | -2,860 | -2,210 | +740 | -710 | -8,530 | +37,610 |
| other (30) | +53,030 | +24,410 | +16,180 | -29,030 | -20,365 | +15,150 | +9,465 | +26,655 | -44,545 | +34,920 | +85,870 | -14,560 |
| PF | +1,510 | -950 | -9,220 | -320 | +1,200 | +19,630 | +11,240 | -6,560 | +440 | +1,330 | +18,300 | +89,080 |
| ni | -2,440 | +820 | +260 | +5,040 | -4,240 | -1,680 | +1,960 | +1,230 | +2,300 | +15,300 | +18,550 | +28,110 |
| TA | -130 | -3,660 | +17,100 | +4,140 | -100 | +6,680 | +2,810 | -160 | +560 | +1,280 | +28,520 | -63,750 |
| SA | -2,280 | -2,140 | -1,800 | +400 | +12,240 | +2,000 | +3,500 | +9,540 | +8,020 | +3,160 | +32,640 | +33,840 |
| cu | -15,000 | +19,750 | +8,250 | +6,700 | +13,900 | -16,450 | -7,450 | +13,500 | +15,900 | -5,000 | +34,100 | +188,550 |
| pp | +1,580 | -2,305 | -5,220 | -4,715 | +935 | +15,195 | +40,680 | -2,775 | +4,835 | +6,940 | +55,150 | -119,430 |
| al | +9,275 | +21,350 | +20,850 | +10,350 | -4,000 | -14,450 | -14,725 | +4,725 | -13,075 | +36,950 | +57,250 | +360,725 |
| cs | +22,040 | +11,050 | +12,910 | +5,690 | +250 | -270 | +610 | +6,260 | +6,400 | -5,490 | +59,450 | +199,960 |
| p | +11,890 | +9,950 | +5,480 | +2,360 | -3,070 | +37,590 | -17,790 | +10,270 | +8,730 | -4,200 | +61,210 | +73,140 |
| l | +11,735 | +10,810 | -39,225 | -7,580 | +14,870 | +42,665 | +41,910 | -9,170 | +10,300 | +12,630 | +88,945 | +226,815 |
| all products | +67,585 | +46,285 | +22,340 | +22,565 | -35,440 | -51,955 | +20,795 | -53,160 | -90,790 | +85,580 | +33,805 | +1,132,310 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | -7,740 | -25,620 | -49,440 | -7,830 | +30,624 | +3,024 | +3,696 | +5,880 | +10,320 | -37,296 | -74,382 |
| fund_v3 | zn | -2,650 | +10,100 | +5,700 | +32,600 | -7,040 | -45,760 | -48,320 | -20,400 | -800 | +2,640 | -73,930 |
| stat_arb | FG | +4,200 | -4,640 | +1,520 | -3,640 | -6,048 | -5,824 | -9,600 | -16,864 | -8,704 | +2,592 | -47,008 |
| ks_ext | IF | +2,550 | +2,430 | +0 | +765 | -27,408 | -1,440 | -6,240 | -2,880 | -672 | -9,216 | -42,111 |
| fund_v3 | pg | +0 | +0 | +0 | +0 | -6,144 | -13,376 | -20,800 | +0 | +0 | +0 | -40,320 |
| ks_branch | al | -10,100 | -10,260 | -8,220 | +1,680 | -6,080 | +608 | +8,864 | +3,776 | -5,984 | -8,416 | -34,132 |
| ks_ext | IH | +4,335 | -3,120 | -8,190 | -4,635 | -22,200 | +768 | +960 | -1,872 | +0 | +936 | -33,018 |
| fund_v3 | pb | -18,450 | -14,250 | +25,200 | +18,900 | -7,280 | -25,760 | +27,520 | -39,920 | -39,840 | +42,560 | -31,320 |
| ks_branch | p | -1,760 | -1,296 | +6,192 | +896 | -5,120 | -3,072 | -17,613 | -2,662 | -3,891 | -2,867 | -31,194 |
| fund_v3 | CY | -4,550 | -11,250 | +600 | -8,500 | -240 | +400 | +160 | -640 | -2,240 | +960 | -25,300 |
| fund_v3 | SF | +840 | +940 | +440 | +1,900 | -704 | -8,320 | -6,336 | -4,960 | -5,824 | +704 | -21,320 |
| chem_fund | UR | +1,020 | -510 | -2,340 | -1,980 | +240 | -48 | -2,880 | -5,952 | -4,512 | -3,456 | -20,418 |
| ks_outright | p | -2,920 | -2,860 | +760 | -20 | -2,304 | -7,072 | -1,344 | -2,496 | -2,112 | +64 | -20,304 |
| stat_arb | pg | +1,180 | -480 | +4,460 | +4,040 | -2,656 | -9,344 | -17,344 | +832 | +4,096 | -4,672 | -19,888 |
| fund_v3 | sp | +2,960 | -20,160 | +4,880 | +4,280 | +5,504 | -9,472 | -4,096 | +1,664 | -6,144 | +1,344 | -19,240 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -86,120 | -7,925 | -238,655 | -158,750 | -3.01 | -23,040 | 37 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -41,992 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +445 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +41,815 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| stat_arb | 8 | 20261217090657_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -3,872 |
| fund_v3 | 18 | 20261222091646_9bfee9a54b60.csv | data | 9bfee9a | 3 | +175 |
| agri_event | 32 | 20261223091406_8f0b7b90cc1f.csv | data | 8f0b7b9 | 7 | -5,375 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-23): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 14 contract(s) (20%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 77 forward day(s), 8 legacy day(s)
merge weights (2026-12-23): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 85 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 73 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 33 day(s), max 12,560 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-23 05:57 UTC
