# Weekly performance - week of 2026-11-30   (5 trading day(s), 2026-11-30 .. 2026-12-04)

- NOTE: 2026-12-04 is PROVISIONAL (16:00 close mark; re-marked to settlement by the next daily run)
- NOTE: backtest row pending on 2026-12-04: expected excludes that sleeve

## Summary
- Book: live net +100,796 (gross +107,995 vs backtest expected +53,011, gap +54,984); prior week net -2,320.
- Strategies: best ks_branch +61,964, worst fund_v3 -21,120.
- Vs backtest: furthest below ks_outright -31,238, furthest above fund_v3 +64,622.
- Sectors: best nonferrous +96,180, worst grains/live -20,920.
- Products: best cu +48,650, SF +37,370, l +30,760; worst i -54,750, pp -50,230, AP -30,780.
- Live-to-date: net +942,175 over 72 days, Sharpe 3.50, max DD -330,281, drawdown now -55,856.

## Book (CNY)
|  | week | prior week | 4 weeks | live-to-date |
|---|---|---|---|---|
| live_gross | +107,995 | -580 | +693,075 | +1,004,775 |
| expected | +53,011 | +134,462 | +722,267 | +1,043,159 |
| gap | +54,984 | -135,042 | -29,192 | -38,384 |
| exec_cost | -13,890 | -6,152 | -10,028 | +74,032 |
| fees | +7,255 | +5,862 | +26,573 | +77,977 |
| live_net | +100,796 | -2,320 | +670,790 | +942,175 |
gap = live gross - expected (scale x weighted as-shipped backtest); exec_cost and fees are costs (+ = paid).

## Strategies (live attributed gross, CNY, worst week first)
| strategy | week | week expected | week gap | prior week | 4 weeks | live-to-date | weight |
|---|---|---|---|---|---|---|---|
| fund_v3 | -21,120 | -85,742 | +64,622 | +16,460 | +395,050 | +650,795 | 2 |
| fpe | -7,248 | +9,222 | -16,469 | +17,843 | +13,571 | +13,571 | 0.1 |
| chem_fund | -6,562 | -15,015 | +8,452 | +20,842 | -56,182 | -31,677 | 1.5 |
| ks_ext | -3,110 | -15,062 | +11,953 | -2,677 | +34,595 | +102,745 | 0.25 |
| agri_event | +0 | +0 | +0 | +0 | +0 | -152,798 | 0 |
| ks_outright | +17,140 | +48,378 | -31,238 | +28,113 | +48,875 | +48,875 | 0.5 |
| china_pairs | +20,872 | +19,725 | +1,148 | -27,000 | +34,702 | +29,126 | 1.5 |
| stat_arb | +43,650 | +34,286 | +10,199 | -6,270 | +15,515 | +77,334 | 1 |
| ks_branch | +61,964 | +57,220 | +4,744 | +21,280 | +229,108 | +260,679 | 0.8 |
| trading/other | +2,408 | +0 | +2,408 | -69,171 | -22,160 | +6,125 | - |
| total | +107,995 | +53,011 | +54,984 | -580 | +693,075 | +1,004,775 | |
holdings attribution from the daily report: previous-day weighted book x scale x settlement move; `trading/other` is the rest of live gross (fills vs settlement on rebalances, lot rounding) so the column foots; its expected is 0, so its gap is its P&L.  A sleeve-day whose backtest row is pending is left out of expected and gap (as in the daily report).

## Sectors (live gross, CNY, worst week first)
| sector | week | prior week | 4 weeks | live-to-date | best product (week) | worst product (week) |
|---|---|---|---|---|---|---|
| grains/live | -20,920 | +26,310 | +69,620 | +170,900 | lh +2,560 | cs -21,490 |
| petchem | -17,840 | -81,925 | -149,200 | -47,940 | l +30,760 | pp -50,230 |
| energy | -16,700 | +25,180 | +22,980 | -20,630 | lu +1,830 | pg -17,120 |
| softs | -14,190 | +89,920 | +108,920 | +106,570 | sp +26,400 | AP -30,780 |
| financial | -3,000 | -45,720 | -2,760 | +8,700 | IF +2,460 | IH -5,460 |
| chem/build | +12,120 | +1,940 | +31,715 | +109,345 | SA +14,720 | FG -19,060 |
| ferrous | +23,335 | +2,330 | +193,325 | +214,910 | SF +37,370 | i -54,750 |
| oilseeds | +49,010 | +21,870 | +54,510 | -96,950 | a +23,400 | y -14,010 |
| nonferrous | +96,180 | -40,485 | +363,965 | +559,870 | cu +48,650 | ao -1,140 |
| total | +107,995 | -580 | +693,075 | +1,004,775 | | |

### Sector x strategy, this week (attributed gross, CNY)
| sector | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | stat_arb | fpe | ks_outright | trading |
|---|---|---|---|---|---|---|---|---|---|
| grains/live | -8,608 | -15,780 | -450 | +0 | +0 | -360 | +0 | +4,715 | -437 |
| petchem | -10,948 | -16,830 | +1,028 | +1,740 | -23,768 | +22,700 | +0 | +14,242 | -6,004 |
| energy | +4,808 | -12,600 | +0 | +388 | +765 | -6,280 | +0 | -1,520 | -2,260 |
| softs | -7,324 | +7,370 | +3,862 | -3,044 | +720 | +6,610 | -30,145 | +4,140 | +3,620 |
| financial | +0 | +0 | +0 | +8,385 | +0 | +0 | +0 | -60 | -11,325 |
| chem/build | -9,024 | +900 | +0 | +225 | +15,720 | +7,350 | +0 | +320 | -3,371 |
| ferrous | +4,696 | -15,250 | +14,055 | +0 | +0 | +7,075 | +21,694 | -8,625 | -310 |
| oilseeds | +35,224 | -500 | +990 | +0 | +0 | +5,060 | -3,056 | +3,745 | +7,547 |
| nonferrous | +53,140 | +31,570 | +1,388 | -10,804 | +0 | +1,495 | +4,260 | +182 | +14,949 |

## Products: 5 worst and 5 best this week (live gross, CNY)
| product | week | prior week | 4 weeks | live-to-date | sector | main driver (week) |
|---|---|---|---|---|---|---|
| i | -54,750 | +11,700 | +24,000 | +9,350 | ferrous | fund_v3 (-30,600) |
| pp | -50,230 | -12,210 | -128,555 | -182,230 | petchem | chem_fund (-24,360) |
| AP | -30,780 | +57,440 | +7,750 | +7,750 | softs | fpe (-30,247) |
| cs | -21,490 | +22,770 | +79,650 | +172,480 | grains/live | fund_v3 (-11,520) |
| FG | -19,060 | +11,000 | -6,580 | +65,820 | chem/build | ks_branch (-19,840) |
| cu | +48,650 | +12,950 | +127,750 | +134,200 | nonferrous | ks_branch (+41,720) |
| SF | +37,370 | -16,040 | +12,140 | +47,890 | ferrous | ks_branch (+18,936) |
| l | +30,760 | +30,445 | +85,930 | +130,415 | petchem | stat_arb (+31,535) |
| sn | +30,620 | -36,670 | -10,940 | +24,050 | nonferrous | ks_branch (+13,808) |
| j | +30,150 | +70,150 | +110,950 | +115,200 | ferrous | fpe (+25,000) |
main driver = the strategy with the largest contribution in the product's direction this week. Daily detail: reports/daily/.

