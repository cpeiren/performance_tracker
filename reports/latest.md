# Performance tracker - 2026-12-24   (reconciled through 2026-12-24)

## ALERTS
- VINTAGE agri_event: 11 historical row(s) restated (net +5,775 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261224090758_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 98 historical row(s) restated (net +3,524 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261224090758_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- VINTAGE stat_arb: 1 historical row(s) restated (net +1,294 CNY, cause data, commit 9f7e9a7) -- kept as vintages/stat_arb/20261224090758_9f7e9a742805.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-24: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 10 new live-window day(s) (max |diff| 22681 CNY, first 2026-09-24); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- BACKTEST REVISED: fund_v3 -- 48 mature row(s) changed since last run (net +27 CNY, largest 2026-01-19 -52049 -> -52045; first 2026-01-14, last 2026-08-13). Regeneration upstream; baseline re-set.
- BACKTEST REVISED: agri_event -- 9 mature row(s) changed since last run (net +5975 CNY, largest 2026-02-24 +47280 -> +50705; first 2026-02-06, last 2026-02-26). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-24: 2 unbenchmarked leg(s), -498 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-12-18: +74425 CNY vs trailing median |resid| 9732, offset by neither neighbour (2026-12-17 +1356, 2026-12-21 +34265) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-24, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -73,040 | expected (1.6 x bt +7,052) = +11,283 | gap -84,323
  exec_cost +8,078 (slip +8,575, unbench -498) | marking -58,760 | bookdiff -2,809 (carry +879, new -3,688) | intraday -985 | offbook +0 (0 contract(s)) | residual -10,243 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -3,448 is held out of resid
  fees +2,051 | broker residual +0 -> live net -75,091

## Cumulative bridge (live since 2026-08-18, 86 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,005,448 | -166,652 | -4,090 | +102,392 | -5,205 | +1,450 | -3,448 | +105,360 | +1,035,255 | -111,492 | +20,194 | +943,957 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 86 | +943,957 | 3.00 | -330,281 | 59% |
| live net last-20d | 20 | +192,048 | 2.93 | -234,280 | 65% | (small sample)
| live net 2026-YTD | 86 | +943,957 | 3.00 | -330,281 | 59% |
| bt scaled live-to-date | 86 | +1,005,448 | 2.95 | -381,526 | 63% |
| bt scaled last-20d | 20 | +200,207 | 2.82 | -257,546 | 55% | (small sample)
| bt scaled 2026-YTD | 86 | +1,005,448 | 2.95 | -381,526 | 63% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| 2026-12-21 | 1129 | 74.6 | +15,545 | +10,175 | +5,370 | +2.32 | 10 | +905 |
| 2026-12-22 | 785 | 45.4 | -8,705 | -11,020 | +2,315 | -1.94 | 5 | -22 |
| 2026-12-23 | 385 | 32.4 | +3,310 | +1,500 | +1,810 | +1.06 | 5 | -65 |
| 2026-12-24 | 937 | 43.7 | +8,575 | +5,378 | +3,198 | +2.11 | 2 | -498 |
| live window (86d) | 43743 | 2516.9 | +141,855 | -2,732 | +144,588 | +0.61 | 433 | +24,798 |
exec-only bps over the window: +0.62; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 61 | 278 | 229.3 | -58,140 | +7,260 | -50,880 | -2.22 |
| IF | 42 | 150 | 184.3 | -34,170 | +4,380 | -29,790 | -1.62 |
| CY | 67 | 533 | 57.4 | +14,300 | +12,750 | +27,050 | +4.72 |
| CJ | 10 | 50 | 1.3 | +26,850 | -525 | +26,325 | +196.12 |
| rb | 73 | 3405 | 103.3 | +21,640 | +3,790 | +25,430 | +2.46 |
| pg | 42 | 82 | 10.4 | +21,310 | +940 | +22,250 | +21.47 |
| y | 74 | 555 | 47.9 | +18,490 | +3,600 | +22,090 | +4.61 |
| zn | 66 | 904 | 112.0 | -26,075 | +4,200 | -21,875 | -1.95 |
| SA | 81 | 2149 | 42.9 | +11,440 | +8,560 | +20,000 | +4.67 |
| pb | 73 | 1765 | 139.4 | +5,375 | +12,725 | +18,100 | +1.30 |
| hc | 77 | 3457 | 111.2 | -28,580 | +11,180 | -17,400 | -1.57 |
| al | 68 | 1008 | 112.3 | +10,125 | +5,188 | +15,312 | +1.36 |
| pp | 80 | 761 | 33.6 | +10,298 | +1,848 | +12,145 | +3.61 |
| sp | 77 | 758 | 35.7 | +7,490 | +4,390 | +11,880 | +3.33 |
| FG | 85 | 2197 | 39.2 | +2,220 | +9,270 | +11,490 | +2.93 |
| other (40) | - | 25691 | 1256.8 | -5,305 | +79,830 | +74,525 | +0.59 |
| all products | - | 43743 | 2516.9 | -2,732 | +169,385 | +166,652 | +0.66 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,575,750 | +406,024 | +415,469 | forward w=0.8 |
| Fundamental factor | yes | +945,784 | +472,914 | +559,063 | forward w=2 |
| Cross-product pairs | yes | +73,600 | +30,219 | +26,288 | forward w=1.5 |
| Calendar extended pool | yes | +611,055 | +39,056 | +55,359 | forward w=0.25 |
| Chemical fundamental | yes | +521,750 | +62,295 | +6,014 | forward w=1.5 |
| Agriculture event-driven | no | -41,445 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +354,214 | +30 | +83,056 | forward w=1 |
| Fund pipeline ensemble | yes | +2,398,456 | +43,693 | +37,540 | forward w=0.1 |
| Outright trend + basis | yes | +614,220 | +64,353 | +84,169 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,620 | named by no book that day or the day before |
| trading bucket | - | - | - | -87,098 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | +7,130 | -42,384 | -3,936 | -4,410 | +38,340 | +0 | -12,688 | +25,343 | +28,620 | +0 | -210 | -15,010 | +20,795 |
| 2026-12-21 | +8,192 | +672 | +1,728 | -13,454 | -20,496 | +0 | -34,088 | +7,013 | -884 | +0 | +90 | -1,933 | -53,160 |
| 2026-12-22 | -10,886 | -72,816 | +5,448 | +5,976 | -3,648 | +0 | -5,024 | -10,665 | -4,284 | +0 | +0 | +5,109 | -90,790 |
| 2026-12-23 | +14,163 | +12,736 | -7,320 | -3,878 | +20,124 | +0 | +10,224 | +4,896 | +9,948 | +0 | +0 | +672 | +61,565 |
| 2026-12-24 | -22,566 | -19,920 | +22,092 | +3,638 | -11,160 | +0 | -3,448 | -8,002 | -4,024 | +0 | +0 | -29,650 | -73,040 |
| sum | +20,286 | -84,682 | +2,367 | -63,810 | +12,026 | +0 | -2,898 | +18,919 | +17,594 | +0 | -120 | -50,515 | -130,835 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +51,904 | +90,831 | +4,968 | -3,736 | -5,100 | +0 | -16,426 | +11,903 | -6,560 | +127,784 |
| 2026-12-21 | -38,451 | +26,195 | -1,884 | -3,276 | +11,508 | +0 | +5,786 | +4,194 | +1,404 | +5,476 |
| 2026-12-22 | +12,704 | -27,255 | -1,572 | +5,032 | -11,016 | +0 | +8,250 | -30,601 | -3,288 | -47,746 |
| 2026-12-23 | +25,485 | +22,227 | -6,096 | +7,028 | +7,536 | +0 | +21,876 | +6,692 | +13,532 | +98,280 |
| 2026-12-24 | -25,197 | -62,149 | +36,216 | +1,020 | +12,888 | +0 | - | -11,627 | -2,376 | -51,225 |
| sum | -3,811 | +12,726 | +32,913 | -50,305 | -6,771 | +0 | +44,964 | -38,489 | +9,071 | +298 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | 12-24 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zn | +12,000 | +17,725 | +29,475 | -30,500 | -48,550 | -43,725 | -25,175 | -1,450 | -9,150 | -21,100 | -120,450 | -63,400 |
| FG | +1,820 | +6,140 | -340 | -22,600 | -8,420 | -11,660 | -21,220 | -15,740 | -280 | -4,180 | -76,480 | +25,340 |
| pg | -480 | +4,460 | +0 | -9,080 | -25,540 | -35,700 | +780 | +3,840 | -9,300 | +6,120 | -64,900 | -88,540 |
| rb | -27,750 | -45,780 | -2,600 | +32,650 | -1,380 | -1,470 | +5,870 | +7,380 | -30,570 | +21,210 | -42,440 | +44,700 |
| eb | +1,875 | -20,610 | -35 | +2,805 | +1,105 | +7,120 | -2,615 | -11,420 | -870 | -14,815 | -37,460 | -27,835 |
| pb | -13,200 | +26,625 | +17,225 | -6,950 | -31,925 | +26,875 | -46,150 | -34,725 | +23,650 | +9,850 | -28,725 | -7,025 |
| v | +2,890 | +3,135 | +4,560 | -4,760 | -32,005 | +4,920 | +5,715 | -3,340 | -10,330 | +1,635 | -27,580 | -37,155 |
| UR | -680 | -2,560 | -2,140 | +380 | +260 | -2,760 | -5,420 | -4,600 | -3,160 | -1,360 | -22,040 | -17,100 |
| sp | -29,980 | +11,660 | +5,140 | +7,180 | -14,080 | -1,220 | +4,820 | -6,940 | +10,240 | -8,020 | -21,200 | +58,260 |
| SR | -940 | +7,600 | -5,870 | -21,630 | +8,020 | +15,750 | +3,640 | -15,930 | -6,010 | -5,550 | -20,920 | +111,090 |
| CF | +12,800 | -1,975 | -3,525 | +950 | +1,250 | +325 | +1,100 | -14,200 | -3,800 | -13,625 | -20,700 | -81,300 |
| a | -5,430 | +150 | -3,480 | +580 | +2,630 | -830 | -580 | -3,280 | +100 | -9,450 | -19,590 | -12,510 |
| SF | -1,650 | +1,480 | +2,150 | +9,850 | -14,110 | +150 | -5,510 | -5,980 | -3,610 | +160 | -17,070 | +47,650 |
| ru | -800 | -700 | -1,350 | -1,700 | +1,800 | +1,200 | -800 | +100 | -2,600 | -11,700 | -16,550 | -18,700 |
| CY | -14,075 | +1,225 | -7,325 | -1,025 | +0 | +2,025 | -1,400 | -750 | +1,925 | +2,850 | -16,550 | -16,700 |
| other (30) | +53,620 | +17,290 | -27,215 | -24,925 | +13,490 | -3,300 | +10,785 | -17,605 | +30,785 | -55,095 | -2,170 | +238,655 |
| lh | +2,640 | +0 | +1,520 | +1,600 | +4,320 | +960 | +2,400 | -4,160 | -1,440 | +10,320 | +18,160 | +35,440 |
| ni | +820 | +260 | +5,040 | -4,240 | -1,680 | +1,960 | +1,230 | +2,300 | +13,100 | -100 | +18,690 | +25,810 |
| PF | -950 | -9,220 | -320 | +1,200 | +19,630 | +11,240 | -6,560 | +440 | -3,270 | +6,650 | +18,840 | +91,130 |
| TA | -3,660 | +17,100 | +4,140 | -100 | +6,680 | +2,810 | -160 | +560 | +80 | +1,250 | +28,700 | -63,700 |
| SA | -2,140 | -1,800 | +400 | +12,240 | +2,000 | +3,500 | +9,540 | +8,020 | +7,240 | -9,180 | +29,820 | +28,740 |
| p | +9,950 | +5,480 | +2,360 | -3,070 | +37,590 | -17,790 | +10,270 | +8,730 | +2,640 | -2,910 | +53,250 | +77,070 |
| pp | -2,305 | -5,220 | -4,715 | +935 | +15,195 | +40,680 | -2,775 | +4,835 | +18,685 | -11,030 | +54,285 | -118,715 |
| cu | +19,750 | +8,250 | +6,700 | +13,900 | -16,450 | -7,450 | +13,500 | +15,900 | -8,000 | +12,200 | +58,300 | +197,750 |
| al | +21,350 | +20,850 | +10,350 | -4,000 | -14,450 | -14,725 | +4,725 | -13,075 | +20,750 | +34,100 | +65,875 | +378,625 |
| l | +10,810 | -39,225 | -7,580 | +14,870 | +42,665 | +41,910 | -9,170 | +10,300 | +24,760 | -11,270 | +78,070 | +227,675 |
| all products | +46,285 | +22,340 | +22,565 | -35,440 | -51,955 | +20,795 | -53,160 | -90,790 | +61,565 | -73,040 | -130,835 | +1,035,255 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | 12-24 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | zn | +10,100 | +5,700 | +32,600 | -7,040 | -45,760 | -48,320 | -20,400 | -800 | -9,680 | -22,400 | -106,000 |
| china_pairs | rb | -25,620 | -49,440 | -7,830 | +30,624 | +3,024 | +3,696 | +5,880 | +10,320 | -37,296 | +8,880 | -57,762 |
| ks_ext | IF | +2,430 | +0 | +765 | -27,408 | -1,440 | -6,240 | -2,880 | -672 | -5,376 | -6,000 | -46,821 |
| stat_arb | FG | -4,640 | +1,520 | -3,640 | -6,048 | -5,824 | -9,600 | -16,864 | -8,704 | +2,592 | +10,240 | -40,968 |
| fund_v3 | pg | +0 | +0 | +0 | -6,144 | -13,376 | -20,800 | +0 | +0 | +0 | +0 | -40,320 |
| ks_branch | al | -10,260 | -8,220 | +1,680 | -6,080 | +608 | +8,864 | +3,776 | -5,984 | -64 | -22,816 | -38,496 |
| ks_branch | p | -1,296 | +6,192 | +896 | -5,120 | -3,072 | -17,613 | -2,662 | -3,891 | -2,458 | -3,072 | -32,096 |
| ks_ext | IH | -3,120 | -8,190 | -4,635 | -22,200 | +768 | +960 | -1,872 | +0 | +360 | +8,184 | -29,745 |
| fund_v3 | SF | +940 | +440 | +1,900 | -704 | -8,320 | -6,336 | -4,960 | -5,824 | -1,216 | -128 | -24,208 |
| fund_v3 | pb | -14,250 | +25,200 | +18,900 | -7,280 | -25,760 | +27,520 | -39,920 | -39,840 | +23,520 | +7,920 | -23,990 |
| stat_arb | pg | -480 | +4,460 | +4,040 | -2,656 | -9,344 | -17,344 | +832 | +4,096 | -11,392 | +4,864 | -22,924 |
| chem_fund | UR | -510 | -2,340 | -1,980 | +240 | -48 | -2,880 | -5,952 | -4,512 | -3,168 | -1,296 | -22,446 |
| trading | m | -68 | -700 | -2,172 | +666 | -812 | +1,301 | +855 | +174 | -203 | -19,742 | -20,700 |
| fund_v3 | SR | -1,560 | +17,700 | -3,500 | -29,600 | +9,216 | +16,128 | +9,728 | -16,384 | -12,736 | -9,568 | -20,576 |
| ks_outright | p | -2,860 | +760 | -20 | -2,304 | -7,072 | -1,344 | -2,496 | -2,112 | -896 | -160 | -18,504 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -80,280 | -34,255 | -233,015 | -158,950 | -2.89 | -34,295 | 38 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -34,016 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +245 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +49,591 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| agri_event | 33 | 20261224090758_8f0b7b90cc1f.csv | data | 8f0b7b9 | 11 | +5,775 |
| fund_v3 | 19 | 20261224090758_9bfee9a54b60.csv | data | 9bfee9a | 98 | +3,524 |
| stat_arb | 9 | 20261224090758_9f7e9a742805.csv | data | 9f7e9a7 | 1 | +1,294 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-24): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 13 contract(s) (18%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 78 forward day(s), 8 legacy day(s)
merge weights (2026-12-24): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 86 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 82 day(s), max 22,681 CNY, 10 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 33 day(s), max 12,560 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-24 05:58 UTC
