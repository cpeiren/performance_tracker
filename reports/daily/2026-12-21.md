# Performance tracker - 2026-12-21   (reconciled through 2026-12-21)

## ALERTS
- VINTAGE agri_event: 11 historical row(s) restated (net -21,660 CNY, cause data, commit 8f0b7b9) -- kept as vintages/agri_event/20261221091041_8f0b7b90cc1f.csv; the bridge keeps the as-shipped pins
- WEIGHTS 2026-10-09: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-16: day's own merge weights not shipped yet -- carried forward from an earlier day.
- WEIGHTS 2026-10-22: day's own merge weights not shipped yet -- carried forward from an earlier day.
- BT PENDING 2026-12-21: no mature backtest row for stat_arb (nonzero weight) -- day reconciled WITHOUT that sleeve's expected; its live P&L sits in bt_pending_live, not resid, until the rows ship.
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
- BACKTEST REVISED: agri_event -- 2 mature row(s) changed since last run (net -600 CNY, largest 2026-02-06 +8495 -> +8045; first 2026-02-06, last 2026-02-26). Regeneration upstream; baseline re-set.
- SLIPPAGE 2026-12-21: 10 unbenchmarked leg(s), +905 CNY exec cost without a shipped decision price.
- RESIDUAL 2026-08-31: -17348 CNY vs trailing median |resid| 2277, offset by neither neighbour (2026-08-27 -4076, 2026-09-01 +29558) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-03: -29049 CNY vs trailing median |resid| 3913, offset by neither neighbour (2026-09-02 -30063, 2026-09-04 -5584) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-09-16: -103509 CNY vs trailing median |resid| 22936, offset by neither neighbour (2026-09-15 -28634, 2026-09-17 +23811) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-26: +29017 CNY vs trailing median |resid| 7638, offset by neither neighbour (2026-10-23 +7825, 2026-10-27 +81673) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-10-27: +81673 CNY vs trailing median |resid| 9046, offset by neither neighbour (2026-10-26 +29017, 2026-10-28 +2573) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)
- RESIDUAL 2026-12-18: +74425 CNY vs trailing median |resid| 9732, offset by neither neighbour (2026-12-17 +1356, 2026-12-21 +37989) -- attribution quality changed. (A break-out that a neighbouring day mirrors is the backtest/live day-window straddle and is not alerted.)

## Latest reconciled day (2026-12-21, forward regime, PROVISIONAL: marked at the 16:00 close, re-marked to settlement after the next capture)
live gross -74,600 | expected (1.6 x bt -10,638) = -17,021 | gap -57,579
  exec_cost +16,450 (slip +15,545, unbench +905) | marking -39,245 | bookdiff -335 (carry +1,071, new -1,406) | intraday +2,726 | offbook +0 (0 contract(s)) | residual +37,989 (live re-marked to first decision, vs the previous backtest row)
  PARTIAL: no backtest row yet for stat_arb -- expected excludes it; its live P&L -42,264 is held out of resid
  fees +3,295 | broker residual +0 -> live net -77,895

## Cumulative bridge (live since 2026-08-18, 83 reconciled days, 1 with a sleeve's backtest pending)
| expected | -exec | +marking | +bookdiff | +intraday | +offbook | +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1,119,477 | -164,058 | -20,460 | +105,752 | -8,453 | +1,450 | -42,264 | +124,635 | +1,116,080 | -106,130 | +15,490 | +1,025,440 |
missing live days excluded: 2026-08-28 (expected +4,849 held in bucket)

## Stats (daily CNY pnl)
| window | days | total | sharpe | mdd | hit |
|---|---|---|---|---|---|
| live net live-to-date | 83 | +1,025,440 | 3.42 | -330,281 | 60% |
| live net last-20d | 20 | +122,369 | 1.66 | -212,549 | 65% | (small sample)
| live net 2026-YTD | 83 | +1,025,440 | 3.42 | -330,281 | 60% |
| bt scaled live-to-date | 83 | +1,119,477 | 3.39 | -381,526 | 64% |
| bt scaled last-20d | 20 | +206,777 | 2.74 | -144,056 | 55% | (small sample)
| bt scaled 2026-YTD | 83 | +1,119,477 | 3.39 | -381,526 | 64% |

## Slippage (+ = cost; bps vs benchmarked notional)
| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |
|---|---|---|---|---|---|---|---|---|
| 2026-12-08 | 817 | 40.6 | +8,595 | +7,538 | +1,058 | +2.55 | 13 | +312 |
| 2026-12-09 | 622 | 34.7 | +2,415 | +562 | +1,852 | +0.70 | 4 | +165 |
| 2026-12-10 | 749 | 38.1 | -1,580 | -2,485 | +905 | -0.46 | 7 | +382 |
| 2026-12-11 | 821 | 42.2 | +3,200 | +1,938 | +1,262 | +0.79 | 6 | +28 |
| 2026-12-14 | 881 | 45.9 | +15,940 | +14,518 | +1,422 | +3.84 | 5 | +1,955 |
| 2026-12-15 | 1946 | 119.8 | +2,580 | -7,550 | +10,130 | +0.24 | 18 | +415 |
| 2026-12-16 | 953 | 53.2 | +4,580 | +768 | +3,812 | +0.99 | 5 | +695 |
| 2026-12-17 | 1317 | 59.1 | +7,235 | -1,995 | +9,230 | +1.29 | 5 | +1,070 |
| 2026-12-18 | 1258 | 58.0 | +5,050 | -3,730 | +8,780 | +0.90 | 5 | +562 |
| 2026-12-21 | 1129 | 74.6 | +15,545 | +10,175 | +5,370 | +2.32 | 10 | +905 |
| live window (83d) | 41636 | 2395.3 | +138,675 | +1,410 | +137,265 | +0.62 | 421 | +25,382 |
exec-only bps over the window: +0.62; benchmark coverage 93% of traded notional

| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |
|---|---|---|---|---|---|---|---|
| IH | 58 | 260 | 214.7 | -56,460 | +7,380 | -49,080 | -2.29 |
| IF | 40 | 140 | 172.7 | -34,170 | +4,560 | -29,610 | -1.71 |
| CJ | 7 | 30 | 0.8 | +26,600 | -325 | +26,275 | +322.81 |
| rb | 71 | 3297 | 100.1 | +22,170 | +3,590 | +25,760 | +2.57 |
| CY | 64 | 484 | 52.3 | +13,488 | +10,462 | +23,950 | +4.58 |
| y | 72 | 547 | 47.3 | +18,640 | +3,570 | +22,210 | +4.70 |
| pg | 40 | 79 | 10.0 | +20,480 | +950 | +21,430 | +21.40 |
| zn | 63 | 865 | 107.4 | -25,675 | +4,375 | -21,300 | -1.98 |
| pb | 70 | 1606 | 126.9 | +8,238 | +12,538 | +20,775 | +1.64 |
| SA | 78 | 2055 | 41.0 | +10,100 | +8,600 | +18,700 | +4.57 |
| hc | 74 | 3349 | 107.8 | -28,230 | +10,920 | -17,310 | -1.61 |
| al | 66 | 987 | 110.3 | +11,075 | +5,388 | +16,462 | +1.49 |
| pp | 77 | 716 | 31.6 | +11,740 | +1,755 | +13,495 | +4.27 |
| FG | 82 | 2124 | 37.9 | +2,630 | +8,840 | +11,470 | +3.03 |
| cs | 80 | 2016 | 49.8 | +5,765 | +5,600 | +11,365 | +2.28 |
| other (40) | - | 23081 | 1184.7 | -4,980 | +74,445 | +69,465 | +0.59 |
| all products | - | 41636 | 2395.3 | +1,410 | +162,648 | +164,058 | +0.68 |
ranked by |all-in| over the live window (all-in = drift + exec = the bridge's exec_cost by product); product bps are vs traded notional

## Per strategy
| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | live attributed | note |
|---|---|---|---|---|---|
| Calendar main pool (branch) | yes | +1,600,970 | +438,306 | +425,050 | forward w=0.8 |
| Fundamental factor | yes | +945,591 | +485,636 | +618,599 | forward w=2 |
| Cross-product pairs | yes | +77,070 | +38,547 | +19,184 | forward w=1.5 |
| Calendar extended pool | yes | +629,415 | +46,400 | +48,997 | forward w=0.25 |
| Chemical fundamental | yes | +523,455 | +66,387 | -11,914 | forward w=1.5 |
| Agriculture event-driven | no | +4,350 | -113,137 | -152,798 | forward w=0 (parked) |
| Factor-neutral stat arb | yes | +394,714 | +64,830 | +73,128 | forward w=1 |
| Fund pipeline ensemble | yes | +2,262,415 | +21,927 | +52,980 | forward w=0.1 |
| Outright trend + basis | yes | +622,005 | +70,581 | +78,649 | forward w=0.5 |
| shared bucket | - | - | - | +3,575 | legacy days only: a contract both per-source books held |
| neither bucket (no target) | - | - | - | +4,620 | named by no book that day or the day before |
| trading bucket | - | - | - | -43,987 | forward days: live P&L minus the strategies' holdings (fills vs settlement on rebalances, lot rounding, scale changes) |
forward days: each strategy is its own previous-day weighted book x scale x the settlement-to-settlement move (holdings); legacy days remain exclusive-holder. The gap tables (attributed - expected) therefore exclude execution, which sits in trading.

## Live P&L by strategy, last 10 reconciled days (attributed gross CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | shared | neither | trading | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-08 | +76,012 | -11,780 | +3,195 | +63 | -1,020 | +0 | -6,150 | -7,948 | +6,698 | +0 | +0 | -11,399 | +47,670 |
| 2026-12-09 | +14,776 | -6,170 | +2,002 | +3,634 | +8,858 | +0 | +3,940 | +4,686 | +3,753 | +0 | +0 | +8,831 | +44,310 |
| 2026-12-10 | +15,256 | +26,090 | -10,005 | +7,719 | +14,992 | +0 | +8,180 | +11,252 | -40 | +0 | +0 | -5,859 | +67,585 |
| 2026-12-11 | +22,836 | +8,290 | -9,292 | -915 | +4,478 | +0 | +3,945 | +13,394 | -6,415 | +0 | +0 | +9,965 | +46,285 |
| 2026-12-14 | +12,848 | +65,760 | -20,692 | -6,074 | +825 | +0 | -5,880 | +764 | -17,500 | +0 | +0 | -7,711 | +22,340 |
| 2026-12-15 | -1,472 | +62,020 | -3,180 | -5,451 | -21,405 | +0 | +9,925 | -17,808 | -3,108 | +0 | +0 | +3,044 | +22,565 |
| 2026-12-16 | +819 | -29,328 | +9,036 | -42,888 | -14,700 | +0 | +23,888 | -13,045 | -5,304 | +0 | +0 | +36,082 | -35,440 |
| 2026-12-17 | -10,778 | -69,712 | +8,484 | +3,646 | +19,668 | +0 | +10,248 | +17,028 | +20,544 | +0 | +0 | -51,083 | -51,955 |
| 2026-12-18 | +7,130 | -42,384 | -3,936 | -4,410 | +38,340 | +0 | -12,688 | +25,343 | +28,620 | +0 | -210 | -15,010 | +20,795 |
| 2026-12-21 | -1,517 | -19,792 | +14,844 | -14,080 | -33,108 | +0 | -42,264 | +8,682 | -4,764 | +0 | +90 | +17,309 | -74,600 |
| sum | +135,910 | -17,006 | -9,544 | -58,757 | +16,928 | +0 | -6,856 | +42,348 | +22,484 | +0 | -120 | -15,831 | +109,555 |
forward days: previous-day weighted book x scale x settlement move per strategy, the rest in trading; total foots to live gross. Live-window sums: 'Per strategy' above; full series: data/per_strategy_daily.csv (attributed)

## Per strategy gap by day, last 10 reconciled days (live attributed - expected, CNY)
| day | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | agri_event | stat_arb | fpe | ks_outright | total |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-08 | -19,516 | +13,799 | -488 | +2,209 | -3,045 | +0 | -1,892 | +16,130 | +17,745 | +24,941 |
| 2026-12-09 | +12,964 | -8,274 | +2,018 | +2,521 | +4,425 | +0 | +1,116 | +3,347 | -8,135 | +9,982 |
| 2026-12-10 | -6,856 | +12,412 | -5,910 | -3,325 | +4,740 | +0 | +3,582 | -984 | +1,048 | +4,707 |
| 2026-12-11 | +15,976 | -45,942 | +4,620 | -8,804 | -11,378 | +0 | -2,196 | +5,776 | -678 | -42,625 |
| 2026-12-14 | -12,088 | +63,583 | -1,402 | +3,617 | -2,535 | +0 | +4,952 | +2,070 | +7,698 | +65,895 |
| 2026-12-15 | -22,016 | -63,802 | -952 | -3,116 | -1,102 | +0 | +2,264 | -15,189 | -2,678 | -106,592 |
| 2026-12-16 | +27,949 | -30,405 | +2,220 | -42,110 | -9,072 | +0 | -5,436 | +1,527 | -2,060 | -57,387 |
| 2026-12-17 | -40,077 | +39,441 | -3,204 | -5,960 | +1,500 | +0 | +25,894 | -13,233 | +4,076 | +8,437 |
| 2026-12-18 | +51,904 | +90,831 | +4,968 | -3,736 | -5,100 | +0 | -16,426 | +11,903 | -6,560 | +127,784 |
| 2026-12-21 | -48,160 | +5,833 | +11,232 | -3,902 | -1,104 | +0 | - | +5,863 | -2,476 | -32,714 |
| sum | -39,920 | +77,477 | +13,101 | -62,606 | -22,671 | +0 | +11,858 | +17,209 | +7,980 | +2,430 |
full series: data/per_strategy_daily.csv (day, strategy, expected, attributed, gap); a strategy's daily total foots to expected - live_gross once the shared, neither and trading buckets are added. '-' = that sleeve's backtest row has not shipped yet (BT PENDING).

## Live P&L by product, last 10 reconciled days (gross CNY, worst first)
| product | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | 10d sum | live window |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pb | -8,300 | -975 | -19,825 | -13,200 | +26,625 | +17,225 | -6,950 | -31,925 | +26,875 | -85,400 | -95,850 | -45,050 |
| zn | +350 | -150 | -6,475 | +12,000 | +17,725 | +29,475 | -30,500 | -48,550 | -43,725 | -25,325 | -95,175 | -31,850 |
| pg | -1,440 | -2,120 | +780 | -480 | +4,460 | +0 | -9,080 | -25,540 | -35,700 | +7,020 | -62,100 | -82,960 |
| FG | +20,480 | +7,040 | +3,980 | +1,820 | +6,140 | -340 | -22,600 | -8,420 | -11,660 | -35,280 | -38,840 | +31,480 |
| rb | -2,000 | +4,320 | -8,890 | -27,750 | -45,780 | -2,600 | +32,650 | -1,380 | -1,470 | +17,750 | -35,150 | +58,560 |
| hc | -5,830 | -1,510 | +1,200 | +14,680 | +23,560 | +1,790 | -28,720 | -1,750 | -13,540 | -12,900 | -23,020 | -53,650 |
| UR | +120 | -2,360 | +980 | -680 | -2,560 | -2,140 | +380 | +260 | -2,760 | -7,260 | -16,020 | -9,820 |
| eb | -3,130 | +7,580 | -325 | +1,875 | -20,610 | -35 | +2,805 | +1,105 | +7,120 | -10,495 | -14,110 | -8,610 |
| j | +4,000 | -700 | +550 | -250 | +1,250 | +600 | -4,300 | +3,500 | -9,600 | -6,300 | -11,250 | +96,100 |
| AP | -13,000 | -3,800 | -2,520 | +540 | +9,360 | -6,040 | -11,620 | +1,820 | +18,060 | -3,720 | -10,920 | -21,260 |
| fu | +0 | +180 | +900 | +3,270 | -3,540 | -2,040 | +8,570 | -10,650 | -2,860 | -4,040 | -10,210 | +35,750 |
| v | +6,315 | -2,145 | +6,325 | +2,890 | +3,135 | +4,560 | -4,760 | -32,005 | +4,920 | +2,475 | -8,290 | -28,360 |
| CY | -1,550 | +20,150 | -6,000 | -14,075 | +1,225 | -7,325 | -1,025 | +0 | +2,025 | -750 | -7,325 | -20,075 |
| CJ | -175 | +25 | -225 | -200 | -525 | -650 | -1,050 | -950 | +350 | -3,500 | -6,900 | -5,100 |
| IH | -600 | +3,540 | +6,240 | -11,100 | -8,760 | -9,540 | -4,980 | +720 | +7,560 | +10,680 | -6,240 | +93,720 |
| other (30) | -17,120 | +22,855 | +33,220 | +38,580 | +620 | -10,610 | +18,315 | +41,620 | +16,875 | -12,495 | +131,860 | +68,455 |
| m | +5,180 | +4,550 | +6,530 | +330 | -4,940 | -10,460 | -7,180 | +2,190 | +15,010 | +14,700 | +25,910 | +44,750 |
| i | +1,100 | +0 | +100 | -450 | +2,050 | +2,350 | -7,700 | +5,800 | -2,200 | +26,500 | +27,550 | +36,950 |
| SA | -2,980 | +2,800 | -2,280 | -2,140 | -1,800 | +400 | +12,240 | +2,000 | +3,500 | +18,360 | +30,100 | +31,480 |
| sp | +22,380 | +8,500 | +11,800 | -29,980 | +11,660 | +5,140 | +7,180 | -14,080 | -1,220 | +9,120 | +30,500 | +67,280 |
| cs | -6,500 | -13,910 | +22,040 | +11,050 | +12,910 | +5,690 | +250 | -270 | +610 | +6,240 | +38,110 | +199,030 |
| pp | +1,725 | +9,585 | +1,580 | -2,305 | -5,220 | -4,715 | +935 | +15,195 | +40,680 | -15,220 | +42,240 | -143,650 |
| al | +27,000 | -6,225 | +9,275 | +21,350 | +20,850 | +10,350 | -4,000 | -14,450 | -14,725 | -5,600 | +43,825 | +326,525 |
| cu | +22,250 | -12,250 | -15,000 | +19,750 | +8,250 | +6,700 | +13,900 | -16,450 | -7,450 | +26,500 | +46,200 | +190,650 |
| p | -7,710 | -640 | +11,890 | +9,950 | +5,480 | +2,360 | -3,070 | +37,590 | -17,790 | +29,170 | +67,230 | +87,510 |
| l | +7,105 | -30 | +11,735 | +10,810 | -39,225 | -7,580 | +14,870 | +42,665 | +41,910 | -14,830 | +67,430 | +198,225 |
| all products | +47,670 | +44,310 | +67,585 | +46,285 | +22,340 | +22,565 | -35,440 | -51,955 | +20,795 | -74,600 | +109,555 | +1,116,080 |
executor total_pnl (holding + trading, settlement-to-settlement once the next capture lands, before fees) summed by product root; 'all products' foots to live gross. Full series: data/product_daily.csv

## Worst (strategy, product) cells, last 10 reconciled days (attributed gross CNY)
| strategy | product | 12-08 | 12-09 | 12-10 | 12-11 | 12-14 | 12-15 | 12-16 | 12-17 | 12-18 | 12-21 | sum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_v3 | pb | -5,950 | -1,600 | -18,450 | -14,250 | +25,200 | +18,900 | -7,280 | -25,760 | +27,520 | -79,040 | -80,710 |
| fund_v3 | zn | +0 | +2,600 | -2,650 | +10,100 | +5,700 | +32,600 | -7,040 | -45,760 | -48,320 | -20,000 | -72,770 |
| stat_arb | FG | +360 | +4,480 | +4,200 | -4,640 | +1,520 | -3,640 | -6,048 | -5,824 | -9,600 | -31,744 | -50,936 |
| fund_v3 | pg | +0 | +0 | +0 | +0 | +0 | +0 | -6,144 | -13,376 | -20,800 | +0 | -40,320 |
| china_pairs | rb | -1,155 | -210 | -7,740 | -25,620 | -49,440 | -7,830 | +30,624 | +3,024 | +3,696 | +15,960 | -38,691 |
| ks_ext | IH | -45 | +3,120 | +4,335 | -3,120 | -8,190 | -4,635 | -22,200 | +768 | +960 | -7,488 | -36,495 |
| ks_branch | al | +1,460 | -1,760 | -10,100 | -10,260 | -8,220 | +1,680 | -6,080 | +608 | +8,864 | -1,472 | -25,280 |
| ks_ext | IF | +6,360 | +930 | +2,550 | +2,430 | +0 | +765 | -27,408 | -1,440 | -6,240 | -480 | -22,533 |
| china_pairs | l | -2,400 | -3,600 | -540 | +3,375 | -10,080 | +0 | +0 | -3,192 | -2,904 | -1,188 | -20,529 |
| trading | sn | -3,244 | -868 | -70 | -4,768 | +1,334 | +2,975 | -934 | -5,404 | -2,756 | -3,251 | -16,985 |
| ks_branch | p | +1,440 | +6,240 | -1,760 | -1,296 | +6,192 | +896 | -5,120 | -3,072 | -17,613 | -2,662 | -16,755 |
| stat_arb | pg | -1,440 | -2,120 | +1,180 | -480 | +4,460 | +4,040 | -2,656 | -9,344 | -17,344 | +7,488 | -16,216 |
| chem_fund | UR | +120 | -2,190 | +1,020 | -510 | -2,340 | -1,980 | +240 | -48 | -2,880 | -7,392 | -15,960 |
| chem_fund | FG | -2,610 | -3,240 | -2,430 | +2,940 | +930 | -2,190 | +1,200 | +3,120 | -5,184 | -8,208 | -15,672 |
| ks_outright | p | +3,180 | +2,760 | -2,920 | -2,860 | +760 | -20 | -2,304 | -7,072 | -1,344 | -5,376 | -15,196 |
same holdings split as 'Live P&L by strategy'; summing a strategy's products reproduces its row there (trading / neither included as their own strategy). Full series: data/strategy_product_daily.csv

## Paper strategies (weight 0 in the forward book: tracked, not traded)
| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause | 60d Sharpe | paper-live since (full) | paper days | book coverage |
|---|---|---|---|---|---|---|---|---|---|
| agri_event | 2026-11-02 | -34,085 | +51,990 | -186,620 | -158,750 | -1.64 | -1,760 | 35 | 100% |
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
| agri_event | +445 |
| stat_arb | +17,968 |
| fpe | +1,488 |
| all | +41,529 |
| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |
|---|---|---|---|---|---|---|
| ks_branch | 2 | 20261102090932_cbbdd7664522.csv | unknown | cbbdd76 | 165 | +341,255 |
| ks_ext | 2 | 20261102090932_1a03a09367cb.csv | unknown | 1a03a09 | 91 | +31,590 |
| china_pairs | 2 | 20261102090932_51a17747e0e0.csv | unknown | 51a1774 | 44 | -46,815 |
| ks_outright | 1 | 20261111091151_49ac2cfb3881.csv | first | 49ac2cf | 0 | +0 |
| fpe | 3 | 20261207090904_c21be2c38329.csv | code | c21be2c | 39 | -13,707 |
| chem_fund | 5 | 20261217090657_a25675fa6463.csv | code | a25675f | 1 | -100 |
| fund_v3 | 17 | 20261217090657_9bfee9a54b60.csv | data | 9bfee9a | 5 | +2 |
| stat_arb | 8 | 20261217090657_9f7e9a742805.csv | data | 9f7e9a7 | 1 | -3,872 |
| agri_event | 31 | 20261221091041_8f0b7b90cc1f.csv | data | 8f0b7b9 | 11 | -21,660 |
full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv

## Data health
decision-price coverage (2026-12-21): 100% of held notional benchmarked (0 contract(s) unbenchmarked); 13 contract(s) (17%) first decided after the 0900 snap, so they straddle their own overnight leg
scale: 1.6 (since 2026-12-15)
regime: forward (merged weighted book) since 2026-08-31; 75 forward day(s), 8 legacy day(s)
merge weights (2026-12-21): ks_branch 0.8, fund_v3 2, china_pairs 1.5, ks_ext 0.25, chem_fund 1.5, agri_event 0, stat_arb 1, fpe 0.1, ks_outright 0.5
as-shipped pins: 83 live day(s) pinned; current series diverges from pins on chem_fund: 30 day(s), max 9,725 CNY, fund_v3: 71 day(s), max 22,683 CNY, ks_branch: 44 day(s), max 82,125 CNY, ks_ext: 35 day(s), max 42,170 CNY, stat_arb: 65 day(s), max 9,328 CNY, china_pairs: 23 day(s), max 10,910 CNY, agri_event: 33 day(s), max 12,560 CNY, fpe: 38 day(s), max 23,783 CNY; standing counts -- a divergence is announced as an alert once, the first run it appears, and kept here afterwards
inbox ks summary mtime: 2026-12-21 05:57 UTC
