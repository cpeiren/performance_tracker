# Weekly performance - week of 2026-11-23   (5 trading day(s), 2026-11-23 .. 2026-11-27)

- NOTE: 2026-11-27 is PROVISIONAL (16:00 close mark; re-marked to settlement by the next daily run)
- NOTE: backtest row pending on 2026-11-27: expected excludes that sleeve

## Summary
- Book: live net +54,696 (gross +56,440 vs backtest expected +116,071, gap -59,631); prior week net +251,784.
- Strategies: best ks_branch +60,964, worst china_pairs -31,162.
- Vs backtest: furthest below ks_ext -35,049, furthest above fund_v3 +30,992.
- Sectors: best softs +83,915, worst petchem -69,970.
- Products: best j +70,400, SR +63,850, AP +56,560; worst jm -74,340, v -70,255, IF -46,260.
- Live-to-date: net +898,395 over 67 days, Sharpe 3.44, max DD -330,281, drawdown now -66,063.

## Book (CNY)
|  | week | prior week | 4 weeks | live-to-date |
|---|---|---|---|---|
| live_gross | +56,440 | +258,545 | +608,675 | +953,800 |
| expected | +116,071 | +212,777 | +686,223 | +971,757 |
| gap | -59,631 | +45,768 | -77,548 | -17,957 |
| exec_cost | -6,152 | +13,555 | +39,928 | +87,922 |
| fees | +5,862 | +6,836 | +25,863 | +70,722 |
| live_net | +54,696 | +251,784 | +587,060 | +898,395 |
gap = live gross - expected (scale x weighted as-shipped backtest); exec_cost and fees are costs (+ = paid).

## Strategies (live attributed gross, CNY, worst week first)
| strategy | week | week expected | week gap | prior week | 4 weeks | live-to-date | weight |
|---|---|---|---|---|---|---|---|
| china_pairs | -31,162 | -25,658 | -5,505 | +30,908 | +26,925 | +4,090 | 1.5 |
| ks_ext | -15,031 | +20,018 | -35,049 | +51,450 | -855 | +93,501 | 0.25 |
| stat_arb | -4,160 | -27,416 | +7,451 | -19,890 | +4,525 | +35,794 | 1 |
| agri_event | +0 | +0 | +0 | +0 | -3,995 | -152,798 | 0 |
| chem_fund | +15,915 | +46,762 | -30,848 | -12,585 | -60,465 | -30,042 | 1.5 |
| ks_outright | +23,835 | +18,265 | +5,570 | -19,722 | +27,458 | +27,458 | 0.5 |
| fpe | +30,957 | +21,009 | +9,948 | -48,137 | +33,934 | +33,934 | 0.1 |
| fund_v3 | +37,810 | +6,818 | +30,992 | +203,510 | +436,470 | +693,265 | 2 |
| ks_branch | +60,964 | +56,272 | +4,692 | +53,076 | +175,520 | +238,399 | 0.8 |
| trading/other | -62,688 | +0 | -62,688 | +19,936 | -30,841 | +10,200 | - |
| total | +56,440 | +116,071 | -59,631 | +258,545 | +608,675 | +953,800 | |
holdings attribution from the daily report: previous-day weighted book x scale x settlement move; `trading/other` is the rest of live gross (fills vs settlement on rebalances, lot rounding) so the column foots; its expected is 0, so its gap is its P&L.  A sleeve-day whose backtest row is pending is left out of expected and gap (as in the daily report).

## Sectors (live gross, CNY, worst week first)
| sector | week | prior week | 4 weeks | live-to-date | best product (week) | worst product (week) |
|---|---|---|---|---|---|---|
| petchem | -69,970 | -18,760 | -168,495 | -18,145 | l +36,580 | v -70,255 |
| financial | -47,880 | +42,480 | -32,760 | +9,540 | IH -1,620 | IF -46,260 |
| ferrous | -360 | +131,680 | +200,185 | +188,885 | j +70,400 | jm -74,340 |
| chem/build | +3,190 | -3,960 | +16,465 | +98,475 | FG +13,080 | UR -7,480 |
| oilseeds | +17,610 | -55,040 | -16,690 | -150,220 | a +13,960 | p -14,420 |
| nonferrous | +17,965 | +130,100 | +342,555 | +522,140 | cu +20,950 | ni -12,120 |
| energy | +24,140 | -4,730 | +81,740 | -4,970 | fu +9,760 | lu -690 |
| grains/live | +27,830 | +38,020 | +70,320 | +193,340 | cs +24,970 | lh -5,600 |
| softs | +83,915 | -1,245 | +115,355 | +114,755 | SR +63,850 | sp -29,420 |
| total | +56,440 | +258,545 | +608,675 | +953,800 | | |

### Sector x strategy, this week (attributed gross, CNY)
| sector | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | stat_arb | fpe | ks_outright | trading | neither |
|---|---|---|---|---|---|---|---|---|---|---|
| petchem | +1,244 | -58,030 | -14,805 | +192 | +7,440 | -15,690 | +0 | +15,838 | -6,624 | +465 |
| financial | +0 | +0 | +0 | +3,885 | +0 | +0 | +0 | +17,280 | -69,045 | +0 |
| ferrous | +35,776 | -24,390 | -15,802 | +0 | +0 | +7,665 | -9,517 | +270 | +5,639 | +0 |
| chem/build | +28,784 | -19,000 | +0 | +128 | -9,180 | +5,680 | +0 | -4,330 | +1,108 | +0 |
| oilseeds | -17,032 | +14,740 | +210 | +0 | +0 | +11,290 | +4,444 | +3,610 | +158 | +190 |
| nonferrous | -43,256 | +88,100 | +412 | -15,251 | +0 | +3,395 | -12,806 | +972 | -3,601 | +0 |
| energy | -1,000 | -6,480 | +0 | -2,110 | +14,445 | +10,670 | +0 | +1,625 | +6,990 | +0 |
| grains/live | +30,776 | +5,220 | -690 | +0 | +0 | -350 | -24 | -3,480 | -3,622 | +0 |
| softs | +25,672 | +37,650 | -488 | -1,875 | +3,210 | -26,820 | +48,861 | -7,950 | +5,655 | +0 |

## Products: 5 worst and 5 best this week (live gross, CNY)
| product | week | prior week | 4 weeks | live-to-date | sector | main driver (week) |
|---|---|---|---|---|---|---|
| jm | -74,340 | +14,070 | -60,270 | -60,270 | ferrous | fpe (-71,754) |
| v | -70,255 | +42,130 | -1,160 | -11,325 | petchem | fund_v3 (-25,570) |
| IF | -46,260 | +10,680 | -68,040 | -96,840 | financial | trading (-43,380) |
| sp | -29,420 | +11,980 | -23,100 | +12,840 | softs | fund_v3 (-22,280) |
| rb | -21,120 | -2,030 | -6,550 | +104,420 | ferrous | china_pairs (-41,940) |
| j | +70,400 | +12,750 | +79,150 | +85,300 | ferrous | fpe (+66,290) |
| SR | +63,850 | +6,330 | +87,930 | +150,290 | softs | fund_v3 (+66,580) |
| AP | +56,560 | -52,330 | +37,650 | +37,650 | softs | fpe (+55,090) |
| hc | +37,320 | +60,480 | +127,940 | -27,560 | ferrous | china_pairs (+27,000) |
| l | +36,580 | +5,305 | +99,785 | +105,790 | petchem | stat_arb (+28,495) |
main driver = the strategy with the largest contribution in the product's direction this week. Daily detail: reports/daily/.

