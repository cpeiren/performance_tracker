# Weekly performance - week of 2026-12-07   (5 trading day(s), 2026-12-07 .. 2026-12-11)

- NOTE: 2026-12-11 is PROVISIONAL (16:00 close mark; re-marked to settlement by the next daily run)
- NOTE: backtest row pending on 2026-12-11: expected excludes that sleeve

## Summary
- Book: live net +154,283 (gross +163,780 vs backtest expected +176,751, gap -12,971); prior week net +126,696.
- Strategies: best ks_branch +135,356, worst china_pairs -23,835.
- Vs backtest: furthest below ks_branch -20,404, furthest above fpe +23,265.
- Sectors: best nonferrous +75,325, worst ferrous -32,205.
- Products: best al +62,450, FG +39,500, OI +34,790; worst rb -48,800, AP -32,970, ss -19,575.
- Live-to-date: net +1,122,358 over 77 days, Sharpe 4.01, max DD -330,281, drawdown now +0.

## Book (CNY)
|  | week | prior week | 4 weeks | live-to-date |
|---|---|---|---|---|
| live_gross | +163,780 | +133,895 | +555,640 | +1,194,455 |
| expected | +176,751 | +52,832 | +576,823 | +1,219,732 |
| gap | -12,971 | +81,063 | -21,183 | -25,277 |
| exec_cost | +33,492 | -13,890 | +27,005 | +107,525 |
| fees | +9,524 | +7,255 | +29,476 | +87,501 |
| live_net | +154,283 | +126,696 | +530,444 | +1,122,358 |
gap = live gross - expected (scale x weighted as-shipped backtest); exec_cost and fees are costs (+ = paid).

## Strategies (live attributed gross, CNY, worst week first)
| strategy | week | week expected | week gap | prior week | 4 weeks | live-to-date | weight |
|---|---|---|---|---|---|---|---|
| china_pairs | -23,835 | -16,650 | -7,185 | +21,938 | +2,010 | +6,356 | 1.5 |
| ks_outright | -7,290 | -15,095 | +7,805 | +26,572 | +27,673 | +51,018 | 0.5 |
| agri_event | +0 | +0 | +0 | +0 | +0 | -152,798 | 0 |
| stat_arb | +3,725 | +7,608 | +682 | +43,980 | +21,545 | +81,388 | 1 |
| fund_v3 | +5,420 | +17,263 | -11,843 | -11,940 | +213,450 | +665,395 | 2 |
| fpe | +5,638 | -17,627 | +23,265 | -2,756 | -27,412 | +23,700 | 0.1 |
| ks_ext | +12,764 | +16,302 | -3,539 | -49 | +61,488 | +118,311 | 0.25 |
| chem_fund | +23,340 | +29,190 | -5,850 | -5,422 | +26,175 | -7,197 | 1.5 |
| ks_branch | +135,356 | +155,760 | -20,404 | +68,128 | +277,840 | +402,199 | 0.8 |
| trading/other | +8,662 | +0 | +8,662 | -6,555 | -47,128 | +6,083 | - |
| total | +163,780 | +176,751 | -12,971 | +133,895 | +555,640 | +1,194,455 | |
holdings attribution from the daily report: previous-day weighted book x scale x settlement move; `trading/other` is the rest of live gross (fills vs settlement on rebalances, lot rounding) so the column foots; its expected is 0, so its gap is its P&L.  A sleeve-day whose backtest row is pending is left out of expected and gap (as in the daily report).

## Sectors (live gross, CNY, worst week first)
| sector | week | prior week | 4 weeks | live-to-date | best product (week) | worst product (week) |
|---|---|---|---|---|---|---|
| ferrous | -32,205 | +19,245 | +121,050 | +178,615 | jm +23,250 | rb -48,800 |
| softs | -12,010 | -10,170 | +66,495 | +98,580 | sp +22,320 | AP -32,970 |
| energy | -9,720 | -20,260 | -9,530 | -33,910 | fu +3,510 | bu -10,660 |
| grains/live | -6,340 | -19,240 | +38,750 | +166,240 | cs +570 | lh -6,320 |
| petchem | +18,755 | +8,195 | -73,735 | -3,150 | v +14,895 | l -10,260 |
| financial | +25,620 | -1,800 | +20,580 | +35,520 | IF +31,320 | IH -5,700 |
| chem/build | +35,195 | +11,700 | +44,875 | +144,120 | FG +39,500 | SA -6,700 |
| oilseeds | +69,160 | +47,860 | +83,850 | -28,940 | OI +34,790 | PK -100 |
| nonferrous | +75,325 | +98,365 | +263,305 | +637,380 | al +62,450 | pb -19,100 |
| total | +163,780 | +133,895 | +555,640 | +1,194,455 | | |

### Sector x strategy, this week (attributed gross, CNY)
| sector | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | stat_arb | fpe | ks_outright | trading | neither |
|---|---|---|---|---|---|---|---|---|---|---|
| ferrous | -16,252 | -4,210 | -21,765 | +0 | +0 | -7,520 | +12,945 | +4,795 | -98 | -100 |
| softs | +22,888 | -17,360 | +5,662 | -4,356 | -1,410 | +3,595 | -30,849 | +5,802 | +4,017 | +0 |
| energy | -5,664 | +3,160 | +0 | -2,188 | +1,470 | -4,370 | +0 | -5,560 | +1,832 | +1,600 |
| grains/live | +40,688 | -53,400 | -1,305 | +0 | +0 | -2,910 | +0 | +6,705 | +3,882 | +0 |
| petchem | +29,036 | +11,860 | -15,390 | +502 | +14,460 | -9,050 | +0 | -13,788 | +1,124 | +0 |
| financial | +0 | +0 | +0 | +17,715 | +0 | +0 | +0 | -2,490 | +10,395 | +0 |
| chem/build | +31,200 | -6,840 | +0 | +375 | +8,820 | +4,510 | +0 | -2,020 | -850 | +0 |
| oilseeds | +39,664 | +180 | +1,500 | +0 | +0 | +12,880 | +22,633 | -6,970 | -727 | +0 |
| nonferrous | -6,204 | +72,030 | +7,462 | +715 | +0 | +6,590 | +909 | +6,235 | -12,412 | +0 |

## Products: 5 worst and 5 best this week (live gross, CNY)
| product | week | prior week | 4 weeks | live-to-date | sector | main driver (week) |
|---|---|---|---|---|---|---|
| rb | -48,800 | -21,410 | -89,280 | +38,290 | ferrous | china_pairs (-45,900) |
| AP | -32,970 | -34,230 | -62,090 | -28,670 | softs | fpe (-32,377) |
| ss | -19,575 | +6,775 | -16,150 | -1,275 | ferrous | fund_v3 (-11,150) |
| pb | -19,100 | -7,400 | -14,750 | +26,650 | nonferrous | fund_v3 (-14,150) |
| sn | -14,620 | +45,640 | -15,110 | +24,450 | nonferrous | ks_branch (-9,960) |
| al | +62,450 | -4,925 | +70,050 | +335,850 | nonferrous | fund_v3 (+55,650) |
| FG | +39,500 | -20,740 | +4,980 | +103,640 | chem/build | ks_branch (+27,536) |
| OI | +34,790 | +9,490 | +46,380 | +26,220 | oilseeds | fpe (+20,588) |
| IF | +31,320 | +2,460 | +360 | -60,900 | financial | trading (+16,515) |
| cu | +27,750 | +45,150 | +144,050 | +158,450 | nonferrous | ks_branch (+26,640) |
main driver = the strategy with the largest contribution in the product's direction this week. Daily detail: reports/daily/.

