# Performance tracker - 2026-12-22   (reconciled through 2026-12-22)

## ALERTS
- VINTAGE fund_v3: 3 historical row(s) restated (net +175 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261222091646_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-22: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 2 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-16); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- SLIPPAGE 2026-12-22: 5 unbenchmarked leg(s), -22 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-12-18: +74425 CNY vs trailing median |resid| 9732, offset by neither neighbour (2026-12-17 +1356, 2026-12-21 +34265) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-22, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -96,170 | expected (1.6 x bt -21,800) = -34,879 | gap -61,291
  exec_cost -8,728 (slip -8,705, unbench -22) | marking -28,170 | bookdiff -3,120 (carry -4,360, new +1,240) | intraday +1,927 | offbook +0 (0 contract(s)) | residual -37,831 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -2,824 is held out of resid
  fees +2,223 | broker residual +0 -> live net -98,393

## Cumulative bridge (live since 2026-08-18, 84 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,044,825 | -155,330 | -27,190 | +103,864 | -6,526 | +1,450 | -2,824 | +83,080 | +1,041,350 | -108,353 | +20,188 | +953,184 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 84 | +953,184 | 3.11 | -330,281 | 60% |
| live net last-20d | 20 | -11,273 | -0.15 | -225,053 | 60% | (small sample)
| live net 2026-YTD | 84 | +953,184 | 3.11 | -330,281 | 60% |
| bt scaled live-to-date | 84 | +1,044,825 | 3.12 | -381,526 | 63% |
| bt scaled last-20d | 20 | +95,529 | 1.23 | -206,885 | 50% | (small sample)
| bt scaled 2026-YTD | 84 | +1,044,825 | 3.12 | -381,526 | 63% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| 2026-12-21 | 1129 | 74.6 | +15,545 | +10,175 | +5,370 | +2.32 | 10 | +905 |
| 2026-12-22 | 785 | 45.4 | -8,705 | -11,020 | +2,315 | -1.94 | 5 | -22 |
| live window (84d) | 42421 | 2440.8 | +129,970 | -9,610 | +139,580 | +0.57 | 426 | +25,360 |
exec-only bps over the window: +0.62; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 59 | 268 | 221.1 | -61,980 | +7,260 | -54,720 | -2.47 |
| IF | 41 | 144 | 177.4 | -34,170 | +4,560 | -29,610 | -1.67 |
| CJ | 8 | 32 | 0.9 | +26,875 | -300 | +26,575 | +306.78 |
| CY | 65 | 513 | 55.3 | +15,088 | +11,438 | +26,525 | +4.80 |
| rb | 72 | 3371 | 102.3 | +21,800 | +3,960 | +25,760 | +2.52 |
| y | 72 | 547 | 47.3 | +18,640 | +3,570 | +22,210 | +4.70 |
| zn | 64 | 869 | 107.9 | -26,150 | +4,425 | -21,725 | -2.01 |
| pg | 40 | 79 | 10.0 | +20,480 | +950 | +21,430 | +21.40 |
| SA | 79 | 2121 | 42.3 | +10,520 | +8,680 | +19,200 | +4.54 |
| pb | 71 | 1730 | 136.6 | +5,288 | +12,338 | +17,625 | +1.29 |
| hc | 75 | 3402 | 109.4 | -28,495 | +11,185 | -17,310 | -1.58 |
| al | 66 | 987 | 110.3 | +11,075 | +5,388 | +16,462 | +1.49 |
| pp | 78 | 723 | 31.9 | +11,862 | +1,738 | +13,600 | +4.26 |
| FG | 83 | 2162 | 38.6 | +2,530 | +8,640 | +11,170 | +2.89 |
| p | 70 | 392 | 36.9 | +6,790 | +4,235 | +11,025 | +2.99 |
| other (40) | - | 25081 | 1212.6 | -9,762 | +76,875 | +67,112 | +0.55 |
| all products | - | 42421 | 2440.8 | -9,610 | +164,940 | +155,330 | +0.64 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,582,540 | +414,716 | +403,507 | forward w=0.8 |
| Fundamental factor | yes | +931,528 | +440,177 | +584,087 | forward w=2 |
| Cross-product pairs | yes | +79,995 | +45,567 | +11,948 | forward w=1.5 |
| Calendar extended pool | yes | +631,775 | +47,344 | +45,833 | forward w=0.25 |
| Chemical fundamental | yes | +526,525 | +73,755 | -2,926 | forward w=1.5 |
| Agriculture event-driven | no | -32,145 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +369,793 | +24,956 | +78,480 | forward w=1 |
| Fund pipeline ensemble | yes | +2,387,017 | +41,863 | +28,037 | forward w=0.1 |
| Outright trend + basis | yes | +620,760 | +69,585 | +76,412 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,620 | named by no book that day or the day before |
| trading bucket | - | - | - | -39,424 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | +7,130 | -42,384 | -3,936 | -4,410 | +38,340 | +0 | -12,688 | +25,343 | +28,620 | +0 | -210 | -15,010 | +20,795 |
| 2026-12-21 | +8,192 | +672 | +1,728 | -13,454 | -20,496 | +0 | -34,088 | +7,013 | -884 | +0 | +90 | -1,933 | -53,160 |
| 2026-12-22 | -31,251 | -54,976 | +5,880 | -3,790 | -3,624 | +0 | -2,824 | -23,274 | -6,116 | +0 | +0 | +23,805 | -96,170 |
| sum | +38,356 | -39,738 | -19,976 | -61,984 | +26,936 | +0 | +4,646 | +25,354 | +13,550 | +0 | -120 | +131 | -12,845 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +51,904 | +90,831 | +4,968 | -3,736 | -5,100 | +0 | -16,426 | +11,903 | -6,560 | +127,784 |
| 2026-12-21 | -38,451 | +26,195 | -1,884 | -3,276 | +11,508 | +0 | +5,786 | +4,194 | +1,404 | +5,476 |
| 2026-12-22 | -7,661 | -9,415 | -1,140 | -4,734 | -10,992 | +0 | - | -43,210 | -5,120 | -82,271 |
| sum | -18,356 | +74,626 | -667 | -68,922 | -18,006 | +0 | +19,537 | -43,799 | -11,005 | -66,593 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zn | -150 | -6,475 | +12,000 | +17,725 | +29,475 | -30,500 | -48,550 | -43,725 | -25,175 | +4,325 | -91,050 | -27,375 |
| pb | -975 | -19,825 | -13,200 | +26,625 | +17,225 | -6,950 | -31,925 | +26,875 | -46,150 | -26,475 | -74,775 | -32,275 |
| pg | -2,120 | +780 | -480 | +4,460 | +0 | -9,080 | -25,540 | -35,700 | +780 | +2,880 | -64,020 | -86,320 |
| FG | +7,040 | +3,980 | +1,820 | +6,140 | -340 | -22,600 | -8,420 | -11,660 | -21,220 | -16,560 | -61,820 | +28,980 |
| rb | +4,320 | -8,890 | -27,750 | -45,780 | -2,600 | +32,650 | -1,380 | -1,470 | +5,870 | -3,000 | -48,030 | +43,680 |
| UR | -2,360 | +980 | -680 | -2,560 | -2,140 | +380 | +260 | -2,760 | -5,420 | -11,680 | -25,980 | -19,660 |
| v | -2,145 | +6,325 | +2,890 | +3,135 | +4,560 | -4,760 | -32,005 | +4,920 | +5,715 | -7,820 | -19,185 | -32,940 |
| eb | +7,580 | -325 | +1,875 | -20,610 | -35 | +2,805 | +1,105 | +7,120 | -2,615 | -14,405 | -17,505 | -15,135 |
| SF | -390 | +2,160 | -1,650 | +1,480 | +2,150 | +9,850 | -14,110 | +150 | -5,510 | -10,260 | -16,130 | +46,820 |
| j | -700 | +550 | -250 | +1,250 | +600 | -4,300 | +3,500 | -9,600 | -6,300 | +0 | -15,250 | +96,100 |
| CJ | +25 | -225 | -200 | -525 | -650 | -1,050 | -950 | +350 | -6,100 | -4,800 | -14,125 | -12,500 |
| a | -700 | +500 | -5,430 | +150 | -3,480 | +580 | +2,630 | -830 | -580 | -5,770 | -12,930 | -5,650 |
| hc | -1,510 | +1,200 | +14,680 | +23,560 | +1,790 | -28,720 | -1,750 | -13,540 | -10,820 | +4,550 | -10,560 | -47,020 |
| CF | -5,325 | +7,575 | +12,800 | -1,975 | -3,525 | +950 | +1,250 | +325 | +1,100 | -22,150 | -8,975 | -71,825 |
| fu | +180 | +900 | +3,270 | -3,540 | -2,040 | +8,570 | -10,650 | -2,860 | -2,210 | -530 | -8,910 | +37,050 |
| other (30) | +35,850 | +44,105 | -32,055 | +1,000 | -36,350 | -28,200 | +29,870 | +47,405 | +48,165 | -28,010 | +81,780 | +180,865 |
| al | -6,225 | +9,275 | +21,350 | +20,850 | +10,350 | -4,000 | -14,450 | -14,725 | +4,725 | -11,275 | +15,875 | +325,575 |
| PF | +1,140 | +1,510 | -950 | -9,220 | -320 | +1,200 | +19,630 | +11,240 | -6,560 | -600 | +17,070 | +86,710 |
| cu | -12,250 | -15,000 | +19,750 | +8,250 | +6,700 | +13,900 | -16,450 | -7,450 | +13,500 | +9,500 | +20,450 | +187,150 |
| OI | +25,370 | -6,350 | +14,790 | +2,680 | +900 | +8,710 | -7,880 | -4,990 | -8,320 | -4,240 | +20,670 | +11,560 |
| TA | -150 | -130 | -3,660 | +17,100 | +4,140 | -100 | +6,680 | +2,810 | -160 | +620 | +27,150 | -64,970 |
| SA | +2,800 | -2,280 | -2,140 | -1,800 | +400 | +12,240 | +2,000 | +3,500 | +9,540 | +12,160 | +36,420 | +34,820 |
| cs | -13,910 | +22,040 | +11,050 | +12,910 | +5,690 | +250 | -270 | +610 | +6,260 | +8,060 | +52,690 | +207,110 |
| p | -640 | +11,890 | +9,950 | +5,480 | +2,360 | -3,070 | +37,590 | -17,790 | +10,270 | +5,760 | +61,800 | +74,370 |
| pp | +9,585 | +1,580 | -2,305 | -5,220 | -4,715 | +935 | +15,195 | +40,680 | -2,775 | +10,280 | +63,240 | -120,925 |
| l | -30 | +11,735 | +10,810 | -39,225 | -7,580 | +14,870 | +42,665 | +41,910 | -9,170 | +13,270 | +79,255 | +217,155 |
| all products | +44,310 | +67,585 | +46,285 | +22,340 | +22,565 | -35,440 | -51,955 | +20,795 | -53,160 | -96,170 | -12,845 | +1,041,350 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | zn | +2,600 | -2,650 | +10,100 | +5,700 | +32,600 | -7,040 | -45,760 | -48,320 | -20,400 | +4,800 | -68,370 |
| fund_v3 | pb | -1,600 | -18,450 | -14,250 | +25,200 | +18,900 | -7,280 | -25,760 | +27,520 | -39,920 | -32,000 | -67,640 |
| china_pairs | rb | -210 | -7,740 | -25,620 | -49,440 | -7,830 | +30,624 | +3,024 | +3,696 | +5,880 | +4,128 | -43,488 |
| ks_ext | IF | +930 | +2,550 | +2,430 | +0 | +765 | -27,408 | -1,440 | -6,240 | -2,880 | -9,408 | -40,701 |
| fund_v3 | pg | +0 | +0 | +0 | +0 | +0 | -6,144 | -13,376 | -20,800 | +0 | +0 | -40,320 |
| stat_arb | FG | +4,480 | +4,200 | -4,640 | +1,520 | -3,640 | -6,048 | -5,824 | -9,600 | -16,864 | -3,264 | -39,680 |
| ks_ext | IH | +3,120 | +4,335 | -3,120 | -8,190 | -4,635 | -22,200 | +768 | +960 | -1,872 | +0 | -30,834 |
| ks_branch | al | -1,760 | -10,100 | -10,260 | -8,220 | +1,680 | -6,080 | +608 | +8,864 | +3,776 | -5,120 | -26,612 |
| chem_fund | UR | -2,190 | +1,020 | -510 | -2,340 | -1,980 | +240 | -48 | -2,880 | -5,952 | -11,520 | -26,160 |
| ks_branch | p | +6,240 | -1,760 | -1,296 | +6,192 | +896 | -5,120 | -3,072 | -17,613 | -2,662 | -6,144 | -24,339 |
| fund_v3 | SF | +200 | +840 | +940 | +440 | +1,900 | -704 | -8,320 | -6,336 | -4,960 | -8,224 | -24,224 |
| stat_arb | pg | -2,120 | +1,180 | -480 | +4,460 | +4,040 | -2,656 | -9,344 | -17,344 | +832 | +3,072 | -18,360 |
| china_pairs | l | -3,600 | -540 | +3,375 | -10,080 | +0 | +0 | -3,192 | -2,904 | -804 | +0 | -17,745 |
| ks_outright | p | +2,760 | -2,920 | -2,860 | +760 | -20 | -2,304 | -7,072 | -1,344 | -2,496 | -2,112 | -17,608 |
| china_pairs | MA | -1,200 | -300 | -1,470 | +4,140 | +2,100 | -2,064 | -8,208 | -7,272 | +432 | -1,080 | -14,922 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -70,580 | +8,435 | -223,115 | -158,750 | -2.47 | -24,685 | 36 | 100% |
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
| agri_event | 31 | 20261221091041_8f0b7b90cc1f.csv | data | 8f0b7b9 | 11 | -21,660 |
| fund_v3 | 18 | 20261222091646_9bfee9a54b60.csv | data | 9bfee9a | 3 | +175 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-22): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 14 contract(s) (20%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 76 forward day(s), 8 legacy day(s)
merge weights (2026-12-22): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 84 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 73 day(s), max 22,683 CNY, 2 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 33 day(s), max 12,560 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-22 05:58 UTC
