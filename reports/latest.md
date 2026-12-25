# Performance tracker - 2026-12-25   (reconciled through 2026-12-25)

## ALERTS
- VINTAGE agri_event: 43 historical row(s) restated (net -1,250 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261225090800_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-25: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
- WEIGHTS CHANGE on 2026-09-01: ks_ext: 0.0->0.25.
- WEIGHTS CHANGE on 2026-09-02: stat_arb: 1.0->0.0.
- WEIGHTS CHANGE on 2026-09-03: stat_arb: 0.0->1.0.
- WEIGHTS CHANGE on 2026-11-02: agri_event: 1.0->0.0.
- WEIGHTS CHANGE on 2026-11-11: fpe: None->0.1, ks_outright: None->0.5.
- BT REVISED vs PINS: agri_event current history differs from pinned as-shipped values on 1 new live-window day(s) (max |diff| 12560 CNY, first 2026-12-08); the bridge keeps the pins.
- MISSING LIVE DAY 2026-08-28: trading day with a backtest row but no daily_pnl/state file; excluded from the bridge, expected pnl held in the missing-day bucket.
- SCALE 2026-08-28: no usable run record; previous scale carried forward.
- SCALE 2026-09-25: no usable run record; previous scale carried forward.
- SCALE CHANGE on 2026-08-27: now 0.2.
- SCALE CHANGE on 2026-09-01: now 0.5.
- SCALE CHANGE on 2026-09-09: now 1.
- SCALE CHANGE on 2026-12-15: now 1.6.
- BACKTEST REVISED: agri_event -- 37 mature row(s) changed since last run (net +275 CNY, largest 2026-03-06 +27930 -> +31080; first 2026-01-05, last 2026-05-06). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-25: 1 unbenchmarked leg(s), -75 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-12-18: +74425 CNY vs trailing median |resid| 9732, offset by neither neighbour (2026-12-17 +1356, 2026-12-21 +34265) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-25, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross +120,350 | expected (1.6 x bt +17,142) = +27,428 | gap +92,922
  exec_cost -1,470 (slip -1,395, unbench -75) | marking +71,685 | bookdiff -1,893 (carry -5,814, new +3,921) | intraday +1,794 | offbook +0 (0 contract(s)) | residual +15,042 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L +4,824 is held out of resid
  fees +2,022 | broker residual +0 -> live net +118,328

## Cumulative bridge (live since 2026-08-18, 87 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,041,918 | -165,182 | +87,610 | +105,786 | -3,411 | +1,450 | +4,824 | +102,626 | +1,175,620 | -113,515 | +20,240 | +1,082,346 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 87 | +1,082,346 | 3.37 | -330,281 | 60% |
| live net last-20d | 20 | +240,967 | 3.60 | -219,669 | 65% | (small sample)
| live net 2026-YTD | 87 | +1,082,346 | 3.37 | -330,281 | 60% |
| bt scaled live-to-date | 87 | +1,041,918 | 3.03 | -381,526 | 63% |
| bt scaled last-20d | 20 | +116,200 | 1.83 | -257,546 | 55% | (small sample)
| bt scaled 2026-YTD | 87 | +1,041,918 | 3.03 | -381,526 | 63% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| 2026-12-21 | 1129 | 74.6 | +15,545 | +10,175 | +5,370 | +2.32 | 10 | +905 |
| 2026-12-22 | 785 | 45.4 | -8,705 | -11,020 | +2,315 | -1.94 | 5 | -22 |
| 2026-12-23 | 385 | 32.4 | +3,310 | +1,500 | +1,810 | +1.06 | 5 | -65 |
| 2026-12-24 | 937 | 43.7 | +8,575 | +5,378 | +3,198 | +2.11 | 2 | -498 |
| 2026-12-25 | 829 | 40.9 | -1,395 | -4,232 | +2,838 | -0.34 | 1 | -75 |
| live window (87d) | 44572 | 2557.9 | +140,460 | -6,965 | +147,425 | +0.59 | 434 | +24,722 |
exec-only bps over the window: +0.62; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 61 | 278 | 229.3 | -58,140 | +7,260 | -50,880 | -2.22 |
| CY | 68 | 549 | 59.0 | +21,800 | +12,700 | +34,500 | +5.85 |
| IF | 42 | 150 | 184.3 | -34,170 | +4,380 | -29,790 | -1.62 |
| CJ | 11 | 54 | 1.4 | +26,900 | -575 | +26,325 | +182.31 |
| rb | 74 | 3425 | 103.9 | +21,380 | +3,690 | +25,070 | +2.41 |
| pg | 43 | 84 | 10.6 | +21,990 | +940 | +22,930 | +21.63 |
| zn | 67 | 915 | 113.4 | -26,175 | +4,150 | -22,025 | -1.94 |
| y | 75 | 561 | 48.4 | +16,645 | +3,855 | +20,500 | +4.23 |
| SA | 82 | 2176 | 43.4 | +11,290 | +8,770 | +20,060 | +4.62 |
| pb | 74 | 1774 | 140.1 | +5,388 | +12,862 | +18,250 | +1.30 |
| hc | 78 | 3460 | 111.2 | -28,565 | +11,195 | -17,370 | -1.56 |
| al | 69 | 1018 | 113.2 | +10,000 | +5,438 | +15,438 | +1.36 |
| cs | 84 | 2210 | 54.5 | +5,735 | +6,240 | +11,975 | +2.20 |
| pp | 81 | 767 | 33.9 | +9,832 | +1,832 | +11,665 | +3.44 |
| p | 72 | 398 | 37.4 | +7,245 | +4,250 | +11,495 | +3.07 |
| other (40) | - | 26753 | 1273.9 | -18,120 | +85,160 | +67,040 | +0.53 |
| all products | - | 44572 | 2557.9 | -6,965 | +172,148 | +165,182 | +0.65 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,565,875 | +393,384 | +487,603 | forward w=0.8 |
| Fundamental factor | yes | +940,437 | +455,804 | +633,479 | forward w=2 |
| Cross-product pairs | yes | +89,605 | +68,631 | +16,675 | forward w=1.5 |
| Calendar extended pool | yes | +611,330 | +39,166 | +50,969 | forward w=0.25 |
| Chemical fundamental | yes | +532,120 | +87,183 | +7,838 | forward w=1.5 |
| Agriculture event-driven | no | -82,145 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +359,865 | +9,072 | +80,200 | forward w=1 |
| Fund pipeline ensemble | yes | +2,272,683 | +23,569 | +12,071 | forward w=0.1 |
| Outright trend + basis | yes | +631,585 | +78,245 | +86,421 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,620 | named by no book that day or the day before |
| trading bucket | - | - | - | -55,032 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | +7,130 | -42,384 | -3,936 | -4,410 | +38,340 | +0 | -12,688 | +25,343 | +28,620 | +0 | -210 | -15,010 | +20,795 |
| 2026-12-21 | +8,192 | +672 | +1,728 | -13,454 | -20,496 | +0 | -34,088 | +7,013 | -884 | +0 | +90 | -1,933 | -53,160 |
| 2026-12-22 | -10,886 | -72,816 | +5,448 | +5,976 | -3,648 | +0 | -5,024 | -10,665 | -4,284 | +0 | +0 | +5,109 | -90,790 |
| 2026-12-23 | +14,163 | +12,736 | -7,320 | -3,878 | +20,124 | +0 | +10,224 | +4,896 | +9,948 | +0 | +0 | +672 | +61,565 |
| 2026-12-24 | -10,080 | +10,496 | -3,516 | +7,056 | -21,480 | +0 | -11,128 | -694 | -8,712 | +0 | +0 | -14,967 | -53,025 |
| 2026-12-25 | +59,648 | +44,000 | +15,996 | -7,808 | +12,144 | +0 | +4,824 | -32,777 | +6,940 | +0 | +0 | +17,383 | +120,350 |
| sum | +69,584 | -18,556 | +2,047 | -67,285 | +9,372 | +0 | -9,699 | -19,944 | +26,261 | +0 | -120 | -28,415 | -36,755 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +51,904 | +90,831 | +4,968 | -3,736 | -5,100 | +0 | -16,426 | +11,903 | -6,560 | +127,784 |
| 2026-12-21 | -38,451 | +26,195 | -1,884 | -3,276 | +11,508 | +0 | +5,786 | +4,194 | +1,404 | +5,476 |
| 2026-12-22 | +12,704 | -27,255 | -1,572 | +5,032 | -11,016 | +0 | +8,250 | -30,601 | -3,288 | -47,746 |
| 2026-12-23 | +25,485 | +22,227 | -6,096 | +7,028 | +7,536 | +0 | +21,876 | +6,692 | +13,532 | +98,280 |
| 2026-12-24 | -12,710 | -31,733 | +10,608 | +4,438 | +2,568 | +0 | -20,170 | -4,319 | -7,064 | -58,382 |
| 2026-12-25 | +72,288 | +61,111 | -22,416 | -7,918 | -12,744 | +0 | - | -12,653 | -6,952 | +70,716 |
| sum | +64,987 | +150,195 | -19,731 | -46,001 | -18,457 | +0 | +26,990 | -49,610 | -1,892 | +106,481 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zn | +17,725 | +29,475 | -30,500 | -48,550 | -43,725 | -25,175 | -1,450 | -9,150 | -11,950 | -19,700 | -143,000 | -73,950 |
| FG | +6,140 | -340 | -22,600 | -8,420 | -11,660 | -21,220 | -15,740 | -280 | -1,040 | -6,920 | -82,080 | +21,560 |
| CF | -1,975 | -3,525 | +950 | +1,250 | +325 | +1,100 | -14,200 | -3,800 | -7,525 | -46,175 | -73,575 | -121,375 |
| pg | +4,460 | +0 | -9,080 | -25,540 | -35,700 | +780 | +3,840 | -9,300 | +6,120 | -680 | -65,100 | -89,220 |
| eb | -20,610 | -35 | +2,805 | +1,105 | +7,120 | -2,615 | -11,420 | -870 | -15,015 | +685 | -38,850 | -27,350 |
| IF | +1,080 | -6,420 | +2,940 | -1,440 | -6,240 | -3,060 | -1,620 | -5,940 | +0 | -10,200 | -30,900 | -92,700 |
| rb | -45,780 | -2,600 | +32,650 | -1,380 | -1,470 | +5,870 | +7,380 | -30,570 | -13,640 | +23,220 | -26,320 | +33,070 |
| SR | +7,600 | -5,870 | -21,630 | +8,020 | +15,750 | +3,640 | -15,930 | -6,010 | -10 | -8,600 | -23,040 | +108,030 |
| UR | -2,560 | -2,140 | +380 | +260 | -2,760 | -5,420 | -4,600 | -3,160 | -1,560 | -1,280 | -22,840 | -18,580 |
| v | +3,135 | +4,560 | -4,760 | -32,005 | +4,920 | +5,715 | -3,340 | -10,330 | -1,500 | +16,460 | -17,145 | -23,830 |
| CJ | -525 | -650 | -1,050 | -950 | +350 | -6,100 | -5,400 | +5,350 | -4,050 | -2,500 | -15,525 | -14,300 |
| a | +150 | -3,480 | +580 | +2,630 | -830 | -580 | -3,280 | +100 | -9,110 | -1,050 | -14,870 | -13,220 |
| j | +1,250 | +600 | -4,300 | +3,500 | -9,600 | -6,300 | +0 | +0 | +0 | +0 | -14,850 | +96,100 |
| SF | +1,480 | +2,150 | +9,850 | -14,110 | +150 | -5,510 | -5,980 | -3,610 | -1,800 | +3,190 | -14,190 | +48,880 |
| fu | -3,540 | -2,040 | +8,570 | -10,650 | -2,860 | -2,210 | +740 | +4,880 | -7,850 | +2,100 | -12,860 | +37,450 |
| other (30) | +34,480 | -2,180 | -30,005 | +3,045 | +53,495 | -24,095 | -63,010 | +55,245 | +42,685 | -500 | +69,160 | +235,610 |
| SA | -1,800 | +400 | +12,240 | +2,000 | +3,500 | +9,540 | +8,020 | +7,240 | -3,700 | -6,920 | +30,520 | +27,300 |
| cs | +12,910 | +5,690 | +250 | -270 | +610 | +6,260 | +6,400 | -2,170 | -16,200 | +18,330 | +31,810 | +205,410 |
| TA | +17,100 | +4,140 | -100 | +6,680 | +2,810 | -160 | +560 | +80 | +1,810 | +1,950 | +34,870 | -61,190 |
| p | +5,480 | +2,360 | -3,070 | +37,590 | -17,790 | +10,270 | +8,730 | +2,640 | -12,540 | +7,400 | +41,070 | +74,840 |
| ni | +260 | +5,040 | -4,240 | -1,680 | +1,960 | +1,230 | +2,300 | +13,100 | +240 | +24,240 | +42,450 | +50,390 |
| CY | +1,225 | -7,325 | -1,025 | +0 | +2,025 | -1,400 | -750 | +1,925 | +575 | +54,200 | +49,450 | +35,225 |
| al | +20,850 | +10,350 | -4,000 | -14,450 | -14,725 | +4,725 | -13,075 | +20,750 | +27,425 | +15,175 | +53,025 | +387,125 |
| pp | -5,220 | -4,715 | +935 | +15,195 | +40,680 | -2,775 | +4,835 | +18,685 | -12,910 | +4,215 | +58,925 | -116,380 |
| l | -39,225 | -7,580 | +14,870 | +42,665 | +41,910 | -9,170 | +10,300 | +24,760 | -18,530 | +710 | +60,710 | +221,125 |
| cu | +8,250 | +6,700 | +13,900 | -16,450 | -7,450 | +13,500 | +15,900 | -8,000 | +7,050 | +53,000 | +86,400 | +245,600 |
| all products | +22,340 | +22,565 | -35,440 | -51,955 | +20,795 | -53,160 | -90,790 | +61,565 | -53,025 | +120,350 | -36,755 | +1,175,620 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 12-22 | 12-23 | 12-24 | 12-25 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | zn | +5,700 | +32,600 | -7,040 | -45,760 | -48,320 | -20,400 | -800 | -9,680 | -12,800 | -20,720 | -127,220 |
| fund_v3 | CF | -1,500 | -2,700 | +1,920 | +3,360 | +480 | +11,040 | -13,440 | -1,920 | -8,640 | -62,400 | -73,800 |
| china_pairs | rb | -49,440 | -7,830 | +30,624 | +3,024 | +3,696 | +5,880 | +10,320 | -37,296 | -21,312 | +4,224 | -58,110 |
| ks_branch | al | -8,220 | +1,680 | -6,080 | +608 | +8,864 | +3,776 | -5,984 | -64 | -16,032 | -35,520 | -56,972 |
| ks_ext | IF | +0 | +765 | -27,408 | -1,440 | -6,240 | -2,880 | -672 | -5,376 | +0 | -10,200 | -53,451 |
| stat_arb | FG | +1,520 | -3,640 | -6,048 | -5,824 | -9,600 | -16,864 | -8,704 | +2,592 | +2,048 | +2,880 | -41,640 |
| fund_v3 | pg | +0 | +0 | -6,144 | -13,376 | -20,800 | +0 | +0 | +0 | +0 | +0 | -40,320 |
| fund_v3 | SR | +17,700 | -3,500 | -29,600 | +9,216 | +16,128 | +9,728 | -16,384 | -12,736 | +1,888 | -24,832 | -32,392 |
| ks_ext | IH | -8,190 | -4,635 | -22,200 | +768 | +960 | -1,872 | +0 | +360 | +5,112 | -1,752 | -31,449 |
| ks_branch | p | +6,192 | +896 | -5,120 | -3,072 | -17,613 | -2,662 | -3,891 | -2,458 | -5,939 | +6,758 | -26,909 |
| fund_v3 | SF | +440 | +1,900 | -704 | -8,320 | -6,336 | -4,960 | -5,824 | -1,216 | -2,144 | +3,136 | -24,028 |
| chem_fund | UR | -2,340 | -1,980 | +240 | -48 | -2,880 | -5,952 | -4,512 | -3,168 | -2,016 | -960 | -23,616 |
| stat_arb | pg | +4,460 | +4,040 | -2,656 | -9,344 | -17,344 | +832 | +4,096 | -11,392 | +4,928 | +0 | -22,380 |
| stat_arb | ni | -1,370 | -1,900 | +320 | +864 | +128 | -704 | -1,472 | -2,208 | -2,368 | -10,080 | -18,790 |
| china_pairs | l | -10,080 | +0 | +0 | -3,192 | -2,904 | -804 | +0 | +0 | +0 | +96 | -16,884 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -121,080 | -77,995 | -273,990 | -159,125 | -3.57 | -72,070 | 39 | 100% |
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
| agri_event | +70 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +49,416 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| fund_v3 | 19 | 20261224090758_9bfee9a54b60.csv | data | 9bfee9a | 98 | +3,524 |
| stat_arb | 9 | 20261224090758_9f7e9a742805.csv | data | 9f7e9a7 | 1 | +1,294 |
| agri_event | 34 | 20261225090800_8f0b7b90cc1f.csv | data | 8f0b7b9 | 43 | -1,250 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-25): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 13 contract(s) (17%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 79 forward day(s), 8 legacy day(s)
merge weights (2026-12-25): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 87 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 82 day(s), max 22,681 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 33 day(s), max 12,560 CNY, 1 NEW, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-25 05:58 UTC
