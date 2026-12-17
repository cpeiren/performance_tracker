# Performance tracker - 2026-12-17   (reconciled through 2026-12-17)

## ALERTS
- VINTAGE chem_fund: 1 historical row(s) restated (net -100 CNY, cause code, commit a25675f) -- kept as vintages/chem_fund/20261217090657_a25675fa6463.csv; the bridge keeps the as-shipped pins
- VINTAGE fund_v3: 5 historical row(s) restated (net +2 CNY, cause data, commit 9bfee9a) -- kept as vintages/fund_v3/20261217090657_9bfee9a54b60.csv; the bridge keeps the as-shipped pins
- VINTAGE stat_arb: 1 historical row(s) restated (net -3,872 CNY, cause data, commit 9f7e9a7) -- kept as vintages/stat_arb/20261217090657_9f7e9a742805.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-17: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: fund_v3 current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 22683 CNY, first 2026-12-14); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- SLIPPAGE 2026-12-17: 5 unbenchmarked leg(s), +1070 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-17, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -78,700 | expected (1.6 x bt +3,961) = +6,337 | gap -85,037
  exec_cost +8,305 (slip +7,235, unbench +1,070) | marking -61,055 | bookdiff -4,397 (carry -1,820, new -2,577) | intraday +257 | offbook +0 (0 contract(s)) | residual -36,001 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +24,464 is held out of resid
  fees +3,274 | broker residual +0 -> live net -81,974

## Cumulative bridge (live since 2026-08-18, 81 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,243,914 | -141,995 | -60,795 | +106,921 | -5,683 | +1,450 | +24,464 | -25,136 | +1,143,140 | -100,118 | +15,459 | +1,058,481 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 81 | +1,058,481 | 3.60 | -330,281 | 60% |
| live net last-20d | 20 | +214,353 | 2.92 | -212,549 | 65% | (small sample)
| live net 2026-YTD | 81 | +1,058,481 | 3.60 | -330,281 | 60% |
| bt scaled live-to-date | 81 | +1,243,914 | 3.89 | -381,526 | 67% |
| bt scaled last-20d | 20 | +409,220 | 5.37 | -144,056 | 65% | (small sample)
| bt scaled 2026-YTD | 81 | +1,243,914 | 3.89 | -381,526 | 67% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | 46 | 1.6 | +5,010 | +5,320 | -310 | +32.25 | 0 | +0 |
| 2026-12-07 | 1262 | 54.9 | +19,705 | +11,220 | +8,485 | +4.57 | 22 | +270 |
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| live window (81d) | 39249 | 2262.7 | +118,080 | -5,035 | +123,115 | +0.56 | 406 | +23,915 |
exec-only bps over the window: +0.59; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 56 | 244 | 201.8 | -48,060 | +6,480 | -41,580 | -2.06 |
| IF | 39 | 134 | 165.7 | -33,000 | +3,930 | -29,070 | -1.75 |
| rb | 69 | 3212 | 97.6 | +23,295 | +3,855 | +27,150 | +2.78 |
| CY | 63 | 477 | 51.5 | +13,575 | +10,550 | +24,125 | +4.68 |
| y | 70 | 540 | 46.7 | +19,145 | +3,595 | +22,740 | +4.87 |
| zn | 61 | 766 | 95.6 | -25,000 | +2,762 | -22,238 | -2.33 |
| pb | 68 | 1551 | 122.7 | +10,162 | +11,938 | +22,100 | +1.80 |
| pg | 39 | 76 | 9.7 | +19,490 | +620 | +20,110 | +20.78 |
| hc | 72 | 3307 | 106.5 | -29,520 | +10,710 | -18,810 | -1.77 |
| pp | 75 | 607 | 26.8 | +16,895 | +980 | +17,875 | +6.67 |
| al | 64 | 978 | 109.4 | +11,662 | +5,100 | +16,762 | +1.53 |
| FG | 80 | 2042 | 36.4 | +3,780 | +8,100 | +11,880 | +3.27 |
| ru | 58 | 222 | 43.0 | +10,500 | +925 | +11,425 | +2.66 |
| SA | 76 | 1655 | 32.9 | +5,380 | +5,960 | +11,340 | +3.45 |
| SF | 73 | 1355 | 39.9 | +10,080 | +880 | +10,960 | +2.75 |
| other (40) | - | 22083 | 1076.6 | -13,420 | +70,645 | +57,225 | +0.53 |
| all products | - | 39249 | 2262.7 | -5,035 | +147,030 | +141,995 | +0.63 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,599,510 | +436,437 | +399,782 | forward w=0.8 |
| Fundamental factor | yes | +995,229 | +644,476 | +622,503 | forward w=2 |
| Cross-product pairs | yes | +79,275 | +43,839 | +14,360 | forward w=1.5 |
| Calendar extended pool | yes | +656,545 | +57,252 | +63,035 | forward w=0.25 |
| Chemical fundamental | yes | +518,690 | +54,951 | -3,502 | forward w=1.5 |
| Agriculture event-driven | no | +35,175 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +402,156 | +76,738 | +142,296 | forward w=1 |
| Fund pipeline ensemble | yes | +2,160,799 | +5,668 | +21,740 | forward w=0.1 |
| Outright trend + basis | yes | +580,890 | +37,689 | +66,725 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,740 | named by no book that day or the day before |
| trading bucket | - | - | - | -39,314 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | -3,480 | -19,470 | +3,870 | +3,485 | -4,628 | +0 | -505 | -5,378 | -7,918 | +0 | +0 | +4,163 | -29,860 |
| 2026-12-07 | +22,296 | -24,370 | -1,462 | +2,206 | +1,695 | +0 | +2,320 | -7,431 | -2,142 | +0 | +1,500 | -18,761 | -24,150 |
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -30,432 | -127,984 | +14,568 | -806 | +33,312 | +0 | +24,464 | +19,814 | +32,476 | +0 | +0 | -44,112 | -78,700 |
| sum | +129,459 | -56,942 | -11,961 | -39,028 | +22,407 | +0 | +64,127 | -1,701 | +500 | +0 | +1,500 | -25,756 | +82,605 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04 | -8,532 | -17,380 | -915 | +2,504 | +6,128 | +0 | -169 | -13,881 | -6,398 | -38,643 |
| 2026-12-07 | -7,152 | +2,802 | +848 | +3,802 | +5,070 | +0 | -2,124 | +7,311 | +6,968 | +17,525 |
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -59,731 | -18,831 | +2,880 | -10,412 | +15,144 | +0 | - | -10,448 | +16,008 | -65,390 |
| sum | -79,002 | -92,037 | +2,918 | -53,113 | +8,374 | +0 | +98 | -4,341 | +29,518 | -187,586 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zn | +975 | -325 | +350 | -150 | -6,475 | +12,000 | +17,725 | +29,475 | -30,500 | -89,100 | -66,025 | -3,350 |
| AP | -12,390 | -14,640 | -13,000 | -3,800 | -2,520 | +540 | +9,360 | -6,040 | -11,620 | +1,260 | -52,850 | -36,160 |
| rb | -3,520 | +6,620 | -2,000 | +4,320 | -8,890 | -27,750 | -45,780 | -2,600 | +32,650 | -1,840 | -48,790 | +41,820 |
| pg | +640 | +3,480 | -1,440 | -2,120 | +780 | -480 | +4,460 | +0 | -9,080 | -42,340 | -46,100 | -71,080 |
| pb | -3,850 | +5,050 | -8,300 | -975 | -19,825 | -13,200 | +26,625 | +17,225 | -6,950 | -26,675 | -30,875 | +18,725 |
| IH | +1,020 | -2,160 | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -9,540 | -4,980 | -1,440 | -27,780 | +73,320 |
| sn | -3,970 | -8,150 | -3,220 | -640 | -400 | -4,340 | +170 | +8,400 | -820 | -5,120 | -18,090 | +24,950 |
| v | -330 | +1,415 | +6,315 | -2,145 | +6,325 | +2,890 | +3,135 | +4,560 | -4,760 | -32,985 | -15,580 | -36,735 |
| SR | -3,440 | -7,800 | -3,960 | +4,980 | +1,940 | -940 | +7,600 | -5,870 | -21,630 | +13,760 | -15,360 | +124,930 |
| hc | +7,640 | -17,260 | -5,830 | -1,510 | +1,200 | +14,680 | +23,560 | +1,790 | -28,720 | -9,490 | -13,940 | -34,950 |
| fu | -6,480 | +1,100 | +0 | +180 | +900 | +3,270 | -3,540 | -2,040 | +8,570 | -14,980 | -13,020 | +38,320 |
| eb | -10,460 | +1,185 | -3,130 | +7,580 | -325 | +1,875 | -20,610 | -35 | +2,805 | +10,210 | -10,905 | +3,870 |
| i | -3,100 | +1,700 | +1,100 | +0 | +100 | -450 | +2,050 | +2,350 | -7,700 | -4,300 | -8,250 | +2,550 |
| br | +2,250 | -750 | -4,000 | -700 | +100 | -600 | -5,250 | +850 | +0 | +0 | -8,100 | -31,425 |
| CY | +2,075 | -2,525 | -1,550 | +20,150 | -6,000 | -14,075 | +1,225 | -7,325 | -1,025 | +2,300 | -6,750 | -19,050 |
| other (30) | -38,315 | -36,395 | +7,415 | +14,740 | +59,745 | +41,580 | -11,085 | -20,760 | +5,815 | +59,850 | +82,590 | +482,490 |
| TA | +2,850 | -980 | -3,070 | -150 | -130 | -3,660 | +17,100 | +4,140 | -100 | +9,040 | +25,040 | -65,880 |
| jm | +4,320 | +23,250 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | +27,570 | -40,230 |
| IF | +3,300 | +5,640 | +2,820 | +2,460 | +1,380 | +18,120 | +1,080 | -6,420 | +2,940 | -1,440 | +29,880 | -65,640 |
| sp | +11,460 | +340 | +22,380 | +8,500 | +11,800 | -29,980 | +11,660 | +5,140 | +7,180 | -16,640 | +31,840 | +56,820 |
| l | -16,280 | -21,140 | +7,105 | -30 | +11,735 | +10,810 | -39,225 | -7,580 | +14,870 | +71,925 | +32,190 | +200,405 |
| SF | +19,430 | +13,380 | +7,020 | -390 | +2,160 | -1,650 | +1,480 | +2,150 | +9,850 | -14,630 | +38,800 | +61,920 |
| cu | +13,000 | +13,750 | +22,250 | -12,250 | -15,000 | +19,750 | +8,250 | +6,700 | +13,900 | -26,800 | +43,550 | +161,250 |
| al | -2,350 | +9,300 | +27,000 | -6,225 | +9,275 | +21,350 | +20,850 | +10,350 | -4,000 | -37,250 | +48,300 | +324,050 |
| pp | -3,655 | +4,325 | +1,725 | +9,585 | +1,580 | -2,305 | -5,220 | -4,715 | +935 | +48,495 | +50,750 | -135,810 |
| p | +9,320 | -2,560 | -7,710 | -640 | +11,890 | +9,950 | +5,480 | +2,360 | -3,070 | +29,490 | +54,510 | +68,030 |
| all products | -29,860 | -24,150 | +47,670 | +44,310 | +67,585 | +46,285 | +22,340 | +22,565 | -35,440 | -78,700 | +82,605 | +1,143,140 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-04 | 12-07 | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| china_pairs | rb | -4,500 | +720 | -1,155 | -210 | -7,740 | -25,620 | -49,440 | -7,830 | +30,624 | +4,032 | -61,119 |
| fund_v3 | zn | -5,100 | -900 | +0 | +2,600 | -2,650 | +10,100 | +5,700 | +32,600 | -7,040 | -89,920 | -54,610 |
| fpe | AP | -11,963 | -15,062 | -12,350 | -3,395 | -2,604 | +564 | +9,776 | -7,068 | -12,218 | +1,354 | -52,966 |
| ks_ext | IH | -1,395 | -405 | -45 | +3,120 | +4,335 | -3,120 | -8,190 | -4,635 | -22,200 | -1,536 | -34,071 |
| ks_branch | al | -9,620 | +4,560 | +1,460 | -1,760 | -10,100 | -10,260 | -8,220 | +1,680 | -6,080 | +9,504 | -28,836 |
| china_pairs | l | -840 | -7,358 | -2,400 | -3,600 | -540 | +3,375 | -10,080 | +0 | +0 | -6,144 | -27,586 |
| fund_v3 | cs | -12,020 | -20,580 | -15,740 | -18,280 | +17,280 | +2,960 | +13,400 | +5,940 | +1,152 | -384 | -26,272 |
| fund_v3 | pg | +1,400 | +0 | +0 | +0 | +0 | +0 | +0 | +0 | -6,144 | -19,392 | -24,136 |
| fund_v3 | pb | -3,950 | +7,300 | -5,950 | -1,600 | -18,450 | -14,250 | +25,200 | +18,900 | -7,280 | -22,960 | -23,040 |
| fund_v3 | SR | +1,040 | -16,740 | -6,240 | -460 | +4,540 | -1,560 | +17,700 | -3,500 | -29,600 | +16,384 | -18,436 |
| fund_v3 | CY | +2,300 | -4,100 | -4,100 | +13,500 | -4,550 | -11,250 | +600 | -8,500 | -240 | +1,040 | -15,300 |
| trading | sn | +3,196 | -1,012 | -3,244 | -868 | -70 | -4,768 | +1,334 | +2,975 | -934 | -10,051 | -13,442 |
| china_pairs | OI | -5,700 | -990 | -840 | -5,700 | +315 | +0 | +0 | +0 | +1,800 | -2,184 | -13,299 |
| trading | pb | +90 | -4,548 | -232 | +8 | -1,191 | -59 | -789 | -2,181 | -110 | -3,395 | -12,407 |
| trading | pg | +0 | +0 | +0 | +0 | -400 | +0 | +0 | -4,040 | -280 | -7,652 | -12,372 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -12,940 | +70,850 | -156,395 | -149,670 | -0.98 | +5,795 | 33 | 100% |
paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move of D, priced like the live attribution, on contracts the day's state capture marks (coverage). Re-entry: owner's call, at an attended morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.

## Backtest vintages (full series kept on every restatement)
expected on the CURRENT series minus expected on the as-shipped pins, live window, weighted CNY (the bridge uses the pins):
| strategy | restated |
|---|---|
| ks_branch | +88,541 |
| fund_v3 | -42,278 |
| china_pairs | -24,878 |
| ks_ext | +6,911 |
| chem_fund | -6,668 |
| agri_event | +9,525 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +50,609 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| agri_event | 30 | 20261216090859_8f0b7b90cc1f.csv | data | 8f0b7b9 | 10 | +400 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| fund_v3 | 17 | 20261217090657_9bfee9a54b60.csv | data | 9bfee9a | 5 | +2 |
| stat_arb | 8 | 20261217090657_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -3,872 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-17): 100% of held notional benchmarked (1 contract(s) unbenchmarked); 14 contract(s) (20%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 73 forward day(s), 8 legacy day(s)
merge weights (2026-12-17): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 81 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 71 day(s), max 22,683 CNY, 1 NEW, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 30 day(s), max 9,930 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-17 05:58 UTC
